enum ClothingCategory {
  top,
  bottom,
  dress,
  outerwear,
  footwear,
  accessory,
}

class ClothingItem {
  const ClothingItem({
    required this.id,
    required this.name,
    required this.category,
    required this.colors,
    this.brand,
    this.imagePath,
    this.favorite = false,
  });

  final String id;
  final String name;
  final ClothingCategory category;
  final List<String> colors;
  final String? brand;
  final String? imagePath;
  final bool favorite;

  ClothingItem copyWith({bool? favorite}) {
    return ClothingItem(
      id: id,
      name: name,
      category: category,
      colors: colors,
      brand: brand,
      imagePath: imagePath,
      favorite: favorite ?? this.favorite,
    );
  }
}

class OutfitRecommendation {
  const OutfitRecommendation({
    required this.title,
    required this.score,
    required this.rationale,
  });

  final String title;
  final double score;
  final List<String> rationale;
}

