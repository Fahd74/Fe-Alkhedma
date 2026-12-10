/// Design System Spacing Tokens
///
/// All spacing values extracted from Figma Design System (Node 1:2).
/// Base scale: 4px increments
/// Source: Alkhedma Home Services Marketplace
/// Last verified: 2024
///
/// Usage:
/// ```dart
/// Padding(padding: EdgeInsets.all(AppSpacing.md))
/// Gap(AppSpacing.sm)
/// ```
class AppSpacing {
  AppSpacing._(); // Private constructor to prevent instantiation

  /// Extra Small spacing - 4px
  /// Used for: tight gaps between small elements (tab items, chip content)
  static const double xs = 4.0;

  /// Small spacing - 8px
  /// Used for: gaps within components (tab bar padding, status chip gap)
  static const double sm = 8.0;

  /// Medium spacing - 12px
  /// Used for: standard gaps and padding (cards, button vertical padding)
  static const double md = 12.0;

  /// Large spacing - 16px
  /// Used for: larger padding (cards, negotiation items, sections)
  static const double lg = 16.0;

  /// Extra Large spacing - 24px
  /// Used for: button horizontal padding, wide gaps
  static const double xl = 24.0;

  // Alias for consistency with Figma naming (2xl = xl in this system)
  static const double xxl = xl;
}
