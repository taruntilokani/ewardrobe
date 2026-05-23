import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:image_picker/image_picker.dart';

import '../../shared/models.dart';

final wardrobeProvider = StateNotifierProvider<WardrobeController, List<ClothingItem>>(
  (ref) => WardrobeController(),
);

class WardrobeController extends StateNotifier<List<ClothingItem>> {
  WardrobeController()
      : super(const [
          ClothingItem(
            id: 'sample-top',
            name: 'Oxford Shirt',
            category: ClothingCategory.top,
            colors: ['#ffffff', '#4978a8'],
            brand: 'Daily',
            favorite: true,
          ),
          ClothingItem(
            id: 'sample-shoes',
            name: 'Black Loafers',
            category: ClothingCategory.footwear,
            colors: ['#111111'],
            brand: 'Classic',
          ),
        ]);

  void add(ClothingItem item) {
    state = [item, ...state];
  }

  void toggleFavorite(String id) {
    state = [
      for (final item in state) item.id == id ? item.copyWith(favorite: !item.favorite) : item,
    ];
  }
}

class WardrobeScreen extends ConsumerWidget {
  const WardrobeScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final items = ref.watch(wardrobeProvider);
    return Scaffold(
      body: GridView.builder(
        padding: const EdgeInsets.all(16),
        gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
          crossAxisCount: 2,
          mainAxisSpacing: 12,
          crossAxisSpacing: 12,
          childAspectRatio: 0.86,
        ),
        itemCount: items.length,
        itemBuilder: (context, index) => _ClothingTile(item: items[index]),
      ),
      floatingActionButton: FloatingActionButton(
        tooltip: 'Add clothing',
        onPressed: () => showModalBottomSheet<void>(
          context: context,
          isScrollControlled: true,
          builder: (_) => const _AddClothingSheet(),
        ),
        child: const Icon(Icons.add),
      ),
    );
  }
}

class _ClothingTile extends ConsumerWidget {
  const _ClothingTile({required this.item});

  final ClothingItem item;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Card(
      clipBehavior: Clip.antiAlias,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(8)),
      child: InkWell(
        onTap: () => ref.read(wardrobeProvider.notifier).toggleFavorite(item.id),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Expanded(
              child: DecoratedBox(
                decoration: BoxDecoration(
                  color: _hexToColor(item.colors.first),
                ),
                child: Icon(
                  _categoryIcon(item.category),
                  color: Theme.of(context).colorScheme.onPrimary,
                  size: 42,
                ),
              ),
            ),
            Padding(
              padding: const EdgeInsets.fromLTRB(10, 8, 10, 10),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    children: [
                      Expanded(
                        child: Text(
                          item.name,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: Theme.of(context).textTheme.titleMedium,
                        ),
                      ),
                      Icon(
                        item.favorite ? Icons.favorite : Icons.favorite_border,
                        size: 18,
                      ),
                    ],
                  ),
                  const SizedBox(height: 4),
                  Text(
                    item.category.name,
                    style: Theme.of(context).textTheme.bodySmall,
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _AddClothingSheet extends ConsumerStatefulWidget {
  const _AddClothingSheet();

  @override
  ConsumerState<_AddClothingSheet> createState() => _AddClothingSheetState();
}

class _AddClothingSheetState extends ConsumerState<_AddClothingSheet> {
  final nameController = TextEditingController();
  final brandController = TextEditingController();
  ClothingCategory category = ClothingCategory.top;
  String color = '#1f7a6d';
  XFile? image;

  @override
  void dispose() {
    nameController.dispose();
    brandController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: EdgeInsets.only(
        left: 16,
        right: 16,
        top: 16,
        bottom: MediaQuery.of(context).viewInsets.bottom + 16,
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text('Add Clothing', style: Theme.of(context).textTheme.titleLarge),
          const SizedBox(height: 12),
          TextField(
            controller: nameController,
            decoration: const InputDecoration(
              labelText: 'Name',
              border: OutlineInputBorder(),
            ),
          ),
          const SizedBox(height: 12),
          TextField(
            controller: brandController,
            decoration: const InputDecoration(
              labelText: 'Brand',
              border: OutlineInputBorder(),
            ),
          ),
          const SizedBox(height: 12),
          DropdownButtonFormField<ClothingCategory>(
            value: category,
            decoration: const InputDecoration(
              labelText: 'Category',
              border: OutlineInputBorder(),
            ),
            items: [
              for (final value in ClothingCategory.values)
                DropdownMenuItem(value: value, child: Text(value.name)),
            ],
            onChanged: (value) => setState(() => category = value ?? category),
          ),
          const SizedBox(height: 12),
          Wrap(
            spacing: 8,
            children: [
              for (final value in ['#1f7a6d', '#111111', '#ffffff', '#4978a8', '#c94f4f'])
                ChoiceChip(
                  label: const SizedBox.shrink(),
                  selected: color == value,
                  avatar: CircleAvatar(backgroundColor: _hexToColor(value)),
                  onSelected: (_) => setState(() => color = value),
                ),
            ],
          ),
          const SizedBox(height: 12),
          Row(
            children: [
              IconButton.filledTonal(
                tooltip: 'Camera',
                onPressed: () async {
                  final picked = await ImagePicker().pickImage(
                    source: ImageSource.camera,
                    imageQuality: 70,
                    maxWidth: 1400,
                  );
                  setState(() => image = picked);
                },
                icon: const Icon(Icons.photo_camera),
              ),
              const SizedBox(width: 8),
              Expanded(
                child: Text(
                  image?.name ?? 'No image',
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                ),
              ),
              FilledButton.icon(
                onPressed: _save,
                icon: const Icon(Icons.check),
                label: const Text('Save'),
              ),
            ],
          ),
        ],
      ),
    );
  }

  void _save() {
    final item = ClothingItem(
      id: DateTime.now().microsecondsSinceEpoch.toString(),
      name: nameController.text.trim().isEmpty ? 'New Item' : nameController.text.trim(),
      category: category,
      colors: [color],
      brand: brandController.text.trim().isEmpty ? null : brandController.text.trim(),
      imagePath: image?.path,
    );
    ref.read(wardrobeProvider.notifier).add(item);
    Navigator.of(context).pop();
  }
}

IconData _categoryIcon(ClothingCategory category) {
  return switch (category) {
    ClothingCategory.top => Icons.dry_cleaning,
    ClothingCategory.bottom => Icons.checkroom,
    ClothingCategory.dress => Icons.woman,
    ClothingCategory.outerwear => Icons.ac_unit,
    ClothingCategory.footwear => Icons.hiking,
    ClothingCategory.accessory => Icons.watch,
  };
}

Color _hexToColor(String hex) {
  final normalized = hex.replaceFirst('#', '');
  return Color(int.parse('ff$normalized', radix: 16));
}

