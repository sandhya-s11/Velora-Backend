# VELORA Premium Design System – Visual Reference Guide

## Color Palette

### Primary Colors
```
Warm Ivory        #F7F3EC  RGB(247, 243, 236)  - Base background
Champagne Beige   #E5D6C3  RGB(229, 214, 195)  - Secondary background
Burgundy          #713B45  RGB(113, 59, 69)    - Primary accent
Charcoal          #25221F  RGB(37, 34, 31)     - Text/dark elements
```

### Secondary Colors
```
Warm Brown        #806047  RGB(128, 96, 71)    - Borders/accents
Deep Brown        #59412F  RGB(89, 65, 47)     - Hover states
Blush Pink        #DBADA4  RGB(219, 169, 180)  - Decorative
Gold              #D7BD93  RGB(215, 189, 147)  - Highlights
Muted Brown       #716B64  RGB(113, 107, 100)  - Secondary text
```

### Status Colors
```
Success           #345B44  RGB(52, 91, 68)     - Positive feedback
Error             #8A3438  RGB(138, 52, 56)    - Error states
Line              #E7DED2  RGB(231, 222, 210)  - Borders
Surface           #FFFDFA  RGB(255, 253, 250)  - Card backgrounds
```

---

## Typography System

### Font Families
```
Display Font:  "Playfair Display", Georgia, "Times New Roman", serif
Body Font:     "DM Sans", "Segoe UI", Arial, sans-serif
```

### Font Sizes (Responsive with clamp())
```
H1:  clamp(2.15rem, 5vw, 3.75rem)   - Page titles
H2:  clamp(1.55rem, 3vw, 2.15rem)   - Section headings
H3:  1.35rem                         - Subsection headings
Body: 1rem                           - Standard text
Small: 0.9rem                        - Secondary text
Tiny: 0.75rem                        - Labels/captions
```

### Line Heights
```
Headings: 1.08 - 1.3
Body: 1.7
Compact: 1.3
```

---

## Spacing System

### Spacing Scale
```
Space-1: 0.25rem (4px)
Space-2: 0.5rem  (8px)
Space-3: 0.75rem (12px)
Space-4: 1rem    (16px)
Space-5: 1.5rem  (24px)
Space-6: 2rem    (32px)
Space-7: 3rem    (48px)
Space-8: 4.5rem  (72px)
```

### Common Spacing Patterns
```
Section padding:     clamp(3.5rem, 8vw, 6rem)
Card padding:        1rem - 1.5rem
Form field gap:      0.45rem
Button padding:      0.75rem 1.2rem
Container width:     min(100% - 3rem, 76rem)
```

---

## Border Radius

```
Small:   0.5rem   (8px)   - Form inputs, small elements
Medium:  1rem     (16px)  - Buttons, dropdowns
Large:   1.5rem   (24px)  - Cards, major containers
Round:   999px            - Pill buttons, avatars
```

---

## Shadow System

### Soft Shadow (Cards, Overlays)
```
0 12px 36px rgba(37, 34, 31, 7%)
```

### Navigation Shadow
```
0 6px 24px rgba(37, 34, 31, 5%)
```

### Depth Shadow (Hover)
```
0 16px 40px rgba(37, 34, 31, 12%)
```

### Drop Shadow (Products)
```
0 8px 16px rgba(80, 50, 20, 35%)
```

---

## Component Styling

### Buttons

**Primary Button**
```
Background:  #713B45 (Burgundy)
Color:       White
Padding:     0.75rem 1.2rem
Border:      None
Radius:      999px (pill)
Shadow:      0 6px 16px rgba(113, 59, 69, 14%)
Hover:       Background darkens to #5D3038
Transition:  160ms ease
```

**Secondary Button**
```
Background:  Transparent
Border:      1px solid #806047 (Warm Brown)
Color:       #59412F (Deep Brown)
Padding:     0.75rem 1.2rem
Radius:      999px
Hover:       Background #EFE7DD
Transition:  160ms ease
```

### Cards

**Standard Card**
```
Background:  #FFFDFA (Surface)
Border:      1px solid #E7DED2 (Line)
Radius:      1.5rem (Large)
Shadow:      0 12px 36px rgba(37, 34, 31, 7%)
Padding:     1rem - 1.5rem
Hover:       Transform translateY(-4px), enhanced shadow
```

### Form Fields

**Input/Textarea**
```
Background:  #FFFDFA (Surface)
Border:      1px solid #CFC2B3
Radius:      0.5rem (Small)
Padding:     0.75rem 0.9rem
Font:        1rem, DM Sans
Color:       #25221F (Charcoal)
Focus:       Outline 3px solid #9A6B75
```

### Navigation

**Primary Navigation Link**
```
Color:       #413A34
Font-size:   0.9rem
Font-weight: 500
Hover:       Color #713B45 (Burgundy)
Transition:  160ms ease
```

---

## Responsive Breakpoints

### Desktop
```
Width: 1920px and above
Layout: Full split layout (auth pages)
Columns: 2+ columns for grids
```

### Large Tablet
```
Width: 900px - 1919px
Layout: Adjusted spacing
Columns: 2 columns for grids
```

### Tablet
```
Width: 720px - 899px
Layout: Single column for some sections
Columns: 1-2 columns
Navigation: Mobile menu appears
```

### Mobile
```
Width: 560px - 719px
Layout: Full single column
Columns: 1 column
Navigation: Hamburger menu
```

### Small Mobile
```
Width: Below 560px
Layout: Minimal spacing
Columns: 1 column
Padding: Reduced to 1rem
```

---

## Animation & Transitions

### Standard Transition
```
Duration: 160ms
Easing:   ease
Properties: color, background, transform, box-shadow
```

### Smooth Transition
```
Duration: 180ms
Easing:   ease
Properties: transform, box-shadow
```

### Quick Transition
```
Duration: 140ms
Easing:   ease
Properties: background, color
```

### Hover Effects
```
Cards:     translateY(-4px) with enhanced shadow
Buttons:   translateY(-1px) with color change
Links:     Color change with underline
Products:  Scale 1.07 with enhanced shadow
```

### Animations
```
Skeleton Shimmer: 1.5s ease-in-out infinite
Auth Float:       6s ease-in-out infinite
Fade In:          300ms ease-out
```

---

## Premium Design Principles

### 1. Visual Hierarchy
- Large, bold headings in serif font
- Clear section separation with spacing
- Numbered indicators for steps
- Color contrast for emphasis

### 2. Whitespace
- Generous padding and margins
- Breathing room around elements
- Clean, uncluttered layouts
- Asymmetrical balance

### 3. Typography
- Serif fonts for headings (elegant)
- Sans-serif for body (readable)
- Responsive sizing with clamp()
- Proper line heights for readability

### 4. Color Usage
- Warm, sophisticated palette
- Burgundy as primary accent
- Subtle gradients for depth
- Consistent color application

### 5. Depth & Shadows
- Soft, subtle shadows
- Layered visual hierarchy
- Depth of field effects
- Realistic lighting simulation

### 6. Interactions
- Smooth, polished transitions
- Meaningful hover states
- Clear feedback on actions
- No jarring animations

### 7. Consistency
- Unified design language
- Consistent spacing patterns
- Aligned components
- Cohesive visual system

---

## Accessibility Features

✓ Proper color contrast ratios
✓ Semantic HTML structure
✓ ARIA labels on interactive elements
✓ Keyboard navigation support
✓ Focus visible states
✓ Alt text on images
✓ Readable font sizes
✓ Clear error messages
✓ Form labels associated with inputs
✓ Skip navigation links

---

## Performance Considerations

✓ Optimized image formats (JPEG, PNG)
✓ CSS-based gradients (no images)
✓ Efficient shadow rendering
✓ Minimal animation overhead
✓ Responsive image scaling
✓ Lazy loading ready
✓ Font optimization
✓ CSS minification
✓ Asset compression

---

## Brand Voice

**Tone**: Sophisticated, professional, welcoming
**Style**: Modern luxury, editorial aesthetic
**Message**: Thoughtful, considered, premium
**Personality**: Elegant, refined, trustworthy

---

## Usage Guidelines

### Do's
✓ Use the defined color palette
✓ Maintain consistent spacing
✓ Apply proper typography hierarchy
✓ Use smooth transitions
✓ Keep layouts clean and spacious
✓ Use official branding assets
✓ Follow responsive breakpoints
✓ Maintain visual consistency

### Don'ts
✗ Don't use bright, saturated colors
✗ Don't overcrowd layouts
✗ Don't use jarring animations
✗ Don't mix font families unnecessarily
✗ Don't ignore responsive design
✗ Don't substitute branding assets
✗ Don't use inconsistent spacing
✗ Don't add unnecessary decorative elements

---

## File References

- **Styles**: `/frontend/src/styles.css`
- **Home Page**: `/frontend/src/pages/HomePage.tsx`
- **Auth Pages**: `/frontend/src/pages/AuthPage.tsx`
- **Branding Assets**: `/frontend/public/assests/branding/`
- **Design System**: This document

---

## Version History

**v1.0** - Phase 1 Complete
- Initial premium design system
- Home page redesign
- Auth pages with background image
- Complete color palette
- Typography system
- Spacing system
- Component styling

---

**Last Updated**: Phase 1 Completion
**Status**: ✅ Active & Ready for Implementation
