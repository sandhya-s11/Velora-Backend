"""
Runs model inference over all catalogue products for a given request,
returns ranked ProductRecommendation objects.
"""
import pandas as pd
import re
import unicodedata
from app.services.model_loader import get_model_bundle
from app.services.catalogue_loader import get_catalogue
from app.utils.feature_engineering import build_feature_rows
from app.models.schemas import ProductRecommendation, RecommendRequest

PRICE_NOTE = (
    "Listed retail price (public_listing_snapshot dated 2026-12-09). "
    "Confirm current corporate/bulk pricing with Kottravai before quoting."
)

_STOP_WORDS = {
    "a", "an", "and", "for", "from", "gift", "gifts", "i", "in", "me", "my",
    "of", "or", "the", "to", "want", "with", "would", "please", "something",
    "that", "this", "like", "looking", "made", "item", "items",
}


def _tokens(value: str) -> set[str]:
    normalised = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode().lower()
    words = re.findall(r"[a-z0-9]+", normalised)
    tokens: set[str] = set()
    for word in words:
        if len(word) > 4 and word.endswith("s"):
            word = word[:-1]
        if word == "jewelry":
            word = "jewellery"
        if word not in _STOP_WORDS and len(word) > 1:
            tokens.add(word)
    return tokens


def run_recommendations(req: RecommendRequest) -> tuple[list[ProductRecommendation], dict]:
    """
    Returns (ranked_recommendations, bundle_meta).
    bundle_meta contains model_name and label_note for the response.
    """
    bundle = get_model_bundle()
    catalogue = get_catalogue()
    pipeline = bundle["model"]

    preferred_categories_lower = [c.strip().casefold() for c in req.preferred_categories]
    preferred_materials_lower = [m.lower() for m in req.preferred_materials]
    preference_tokens = _tokens(req.product_preferences)
    recipient_tokens = _tokens(req.recipient_description)

    feature_df = build_feature_rows(
        catalogue=catalogue,
        occasion=req.occasion,
        recipient_type=req.recipient_type,
        recipient_count=req.recipient_count,
        budget_per_person_inr=req.budget_per_person_inr,
        sustainability_priority=req.sustainability_priority,
        preferred_categories=req.preferred_categories,
        preferred_materials=req.preferred_materials,
    )

    # predict_proba returns [[p_class0, p_class1], ...]
    # class 1 = relevant
    proba = pipeline.predict_proba(feature_df)
    labels = pipeline.predict(feature_df)

    recommendations: list[ProductRecommendation] = []
    for i, (_, product) in enumerate(catalogue.iterrows()):
        price = float(product["listed_sale_price_inr"])
        category = str(product["category"])
        material = str(product["material_as_listed"])

        category_matched = category.strip().casefold() in preferred_categories_lower
        # Selected catalogue categories are explicit customer constraints, not
        # just soft ranking signals. Do not build hampers from other categories.
        if preferred_categories_lower and not category_matched:
            continue
        material_matched = bool(preferred_materials_lower) and any(
            m in material.lower() for m in preferred_materials_lower
        )

        product_text = " ".join(str(product.get(field, "")) for field in (
            "product_name", "category", "product_type", "material_as_listed", "tags", "occasion_tags"
        ))
        product_tokens = _tokens(product_text)
        product_match = (
            len(preference_tokens & product_tokens) / len(preference_tokens)
            if preference_tokens else 0.0
        )
        recipient_match = (
            len(recipient_tokens & product_tokens) / len(recipient_tokens)
            if recipient_tokens else 0.0
        )
        model_score = float(proba[i][1])
        if preference_tokens or recipient_tokens:
            text_match = (0.8 * product_match) + (0.2 * recipient_match)
            relevance_score = (0.4 * model_score) + (0.6 * text_match)
        else:
            relevance_score = model_score

        recommendations.append(ProductRecommendation(
            product_id=str(product["product_id"]),
            product_name=str(product["product_name"]),
            category=category,
            listed_sale_price_inr=price,
            listed_regular_price_inr=float(product["listed_regular_price_inr"]),
            material_as_listed=material,
            product_type=str(product["product_type"]),
            sustainability_evidence_note=str(product["sustainability_evidence_note"]),
            stock_quantity=str(product["stock_quantity"]),
            minimum_order_quantity=str(product["minimum_order_quantity"]),
            custom_branding_available=str(product["custom_branding_available"]),
            bulk_availability=str(product["bulk_availability"]),
            product_page_url=str(product.get("product_page_url", "")),
            relevance_score=round(relevance_score, 4),
            relevance_label=int(labels[i]),
            within_budget=price <= req.budget_per_person_inr,
            category_matched=category_matched,
            material_matched=material_matched,
            image_filename=str(product["image_filename"]),
            image_url_path=str(product["image_url_path"]),
            price_usage_note=str(product["price_usage_note"]),
            data_status=str(product["data_status"]),
        ))

    # Return the scored catalogue to the optimiser; it checks each complete
    # combination against the per-person budget before returning hamper options.
    recommendations.sort(key=lambda r: r.relevance_score, reverse=True)

    meta = {
        "model_name": bundle["model_name"],
        "label_note": bundle["label_note"],
    }
    return recommendations, meta
