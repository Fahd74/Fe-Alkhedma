import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';

/// Design System Typography Tokens
///
/// All text styles extracted from Figma Design System (Node 1:2).
/// Fonts: Cairo (Arabic) and Poppins (Latin numerals for prices)
/// Source: Alkhedma Home Services Marketplace
/// Last verified: 2024
///
/// Usage:
/// ```dart
/// Text('تأكيد', style: AppTypography.buttonLabel)
/// Text('EGP 450', style: AppTypography.priceLarge)
/// ```
class AppTypography {
  AppTypography._(); // Private constructor to prevent instantiation

  // ============================================================================
  // BUTTON TEXT STYLE
  // ============================================================================

  /// Button Label
  /// Font: Cairo Bold, 16px, 24px line height
  /// Used for: button text across all button variants
  static final TextStyle buttonLabel = GoogleFonts.cairo(
    fontWeight: FontWeight.w700, // Bold
    fontSize: 16,
    height: 24 / 16, // Line height 24px
    letterSpacing: 0,
  );

  // ============================================================================
  // HEADING STYLES
  // ============================================================================

  /// Section Heading
  /// Font: Cairo SemiBold, 17px, 26px line height
  /// Used for: section titles, card headers
  static final TextStyle headingSection = GoogleFonts.cairo(
    fontWeight: FontWeight.w600, // SemiBold
    fontSize: 17,
    height: 26 / 17, // Line height 26px
    letterSpacing: 0,
  );

  // ============================================================================
  // BODY TEXT STYLES
  // ============================================================================

  /// Body Small
  /// Font: Cairo Medium, 13px, 20px line height
  /// Used for: small body text, tabs, status chips, negotiation sender names
  static final TextStyle bodySmall = GoogleFonts.cairo(
    fontWeight: FontWeight.w500, // Medium
    fontSize: 13,
    height: 20 / 13, // Line height 20px
    letterSpacing: 0,
  );

  // ============================================================================
  // INPUT FIELD STYLES
  // ============================================================================

  /// Input Label & Value
  /// Font: Cairo Medium, 14px, 22px line height
  /// Used for: input field labels and entered values
  static final TextStyle inputLabel = GoogleFonts.cairo(
    fontWeight: FontWeight.w500, // Medium
    fontSize: 14,
    height: 22 / 14, // Line height 22px
    letterSpacing: 0,
  );

  // ============================================================================
  // CAPTION STYLES
  // ============================================================================

  /// Caption Regular
  /// Font: Cairo Regular, 12px, 18px line height
  /// Used for: timestamps, hints, captions, floor notes
  static final TextStyle captionRegular = GoogleFonts.cairo(
    fontWeight: FontWeight.w400, // Regular
    fontSize: 12,
    height: 18 / 12, // Line height 18px
    letterSpacing: 0,
  );

  // ============================================================================
  // PRICE/NUMBER STYLES (Poppins for Latin numerals)
  // ============================================================================

  /// Price Small (Negotiation)
  /// Font: Poppins SemiBold, 17px, 24px line height
  /// Used for: negotiation item prices
  static final TextStyle priceSmall = GoogleFonts.poppins(
    fontWeight: FontWeight.w600, // SemiBold
    fontSize: 17,
    height: 24 / 17, // Line height 24px
    letterSpacing: 0,
  );

  /// Price Large (Quote Card)
  /// Font: Poppins SemiBold, 28px, 36px line height
  /// Used for: quote card main price display
  static final TextStyle priceLarge = GoogleFonts.poppins(
    fontWeight: FontWeight.w600, // SemiBold
    fontSize: 28,
    height: 36 / 28, // Line height 36px
    letterSpacing: 0,
  );

  // ============================================================================
  // HELPER METHODS (for color variants)
  // ============================================================================

  /// Apply color to any text style
  ///
  /// Example:
  /// ```dart
  /// Text('Hello', style: AppTypography.withColor(AppTypography.bodySmall, AppColors.textPrimary))
  /// ```
  static TextStyle withColor(TextStyle baseStyle, Color color) {
    return baseStyle.copyWith(color: color);
  }

  /// Apply opacity to any text style
  ///
  /// Example:
  /// ```dart
  /// Text('Disabled', style: AppTypography.withOpacity(AppTypography.buttonLabel, 0.5))
  /// ```
  static TextStyle withOpacity(TextStyle baseStyle, double opacity) {
    return baseStyle.copyWith(
      color: (baseStyle.color ?? const Color(0xFF000000)).withOpacity(opacity),
    );
  }
}
