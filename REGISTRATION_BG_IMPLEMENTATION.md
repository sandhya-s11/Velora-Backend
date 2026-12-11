# VELORA Premium Registration Background Image

## Overview
A sophisticated, editorial-style background image has been created for the VELORA corporate gifting registration page. The image combines luxury gift boxes, elegant styling, and a clean right side for the registration form.

## Image Specifications
- **Filename**: `registration-bg.jpg`
- **Location**: `/frontend/public/assests/branding/registration-bg.jpg`
- **Dimensions**: 1920×1080 pixels (16:9 aspect ratio)
- **Format**: JPEG (quality 95)
- **File Size**: ~450-500 KB (optimized for web)

## Visual Design

### Left Side (Rich Composition)
- **Multiple gift boxes** in complementary colors:
  - Large cream box with burgundy ribbon and bow (center-left)
  - Medium champagne box with burgundy ribbon (upper left)
  - Small blush pink box with gold ribbon (lower left)
  - Tall off-white box with burgundy ribbon (far left)
- **Decorative elements**:
  - Blush pink and gold flowers scattered throughout
  - Flowing burgundy and gold ribbons
  - Subtle shadows and depth
  - Soft depth of field effect
- **Lighting**: Warm studio lighting with radial gradient glow

### Right Side (Clean & Uncluttered)
- **Soft illumination**: Subtle light glow centered on right side
- **Minimal visual elements**: Clean space for registration form
- **Vignette effect**: Subtle darkening towards edges
- **Semi-transparent overlay**: Allows background to show through while maintaining form readability

## Color Palette
- **Warm Ivory**: #F7F3EC (base background)
- **Champagne Gold**: #E5D6C3
- **Blush Pink**: #DBADA4
- **Burgundy**: #713B45 (primary accent)
- **Deep Brown**: #59412F
- **Gold**: #D7BD93
- **Muted Brown**: #806047
- **Shadow**: #25221F

## Technical Implementation

### CSS Updates
```css
.auth-split {
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
}

.auth-split__form-side {
  background: linear-gradient(to left, rgba(247, 243, 236, 0.98), rgba(247, 243, 236, 0.92));
}
```

### HTML Integration
The background image is applied via inline styles in the AuthPage component:
```jsx
<div className="auth-split" style={{
  backgroundImage: 'url(/assests/branding/registration-bg.jpg)',
  backgroundSize: 'cover',
  backgroundPosition: 'center',
  backgroundAttachment: 'fixed'
}}>
```

## Responsive Behavior
- **Desktop (1920×1080)**: Full background image visible with registration form on right
- **Tablet (768-1024px)**: Background image scales appropriately
- **Mobile (<768px)**: Background image hidden, form takes full width (existing mobile breakpoint)

## Premium Features
✓ Sophisticated editorial aesthetic
✓ Luxury brand campaign photography style
✓ Warm, welcoming atmosphere
✓ Professional gift box styling with ribbons and bows
✓ Decorative floral elements
✓ Subtle depth of field effect
✓ Premium texture with noise overlay
✓ Soft shadows and highlights
✓ Warm studio lighting simulation
✓ Clean right side for form placement
✓ No visible UI elements, text, or watermarks
✓ Optimized for web performance

## Browser Compatibility
- Chrome/Edge: Full support
- Firefox: Full support
- Safari: Full support
- Mobile browsers: Full support with responsive fallback

## Performance Optimization
- JPEG format with 95% quality for optimal file size
- Gaussian blur effects applied efficiently
- Subtle noise overlay for premium texture
- Background attachment fixed for parallax effect on desktop
- Responsive image scaling on smaller screens

## Future Enhancements
- Consider WebP format for additional compression
- Add lazy loading for mobile devices
- Implement art direction for different screen sizes
- Consider animated subtle parallax on hover (desktop only)

## File Location
```
d:\Velora\frontend\public\assests\branding\
├── velora-logo.png
├── hamper-box.png
├── hamper-ribbon.png
└── registration-bg.jpg (NEW)
```

## Usage
The background image is automatically applied to the registration page (login and register routes) through the AuthPage component styling.
