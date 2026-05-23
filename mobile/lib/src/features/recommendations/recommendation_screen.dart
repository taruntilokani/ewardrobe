import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../shared/models.dart';
import '../wardrobe/wardrobe_screen.dart';

final recommendationProvider =
    StateNotifierProvider<RecommendationController, OutfitRecommendation?>(
  (ref) => RecommendationController(ref),
);

class RecommendationController extends StateNotifier<OutfitRecommendation?> {
  RecommendationController(this.ref) : super(null);

  final Ref ref;

  void generate({required String occasion, required String weather}) {
    final items = ref.read(wardrobeProvider);
    final favorites = items.where((item) => item.favorite).length;
    final score = items.isEmpty
        ? 0.0
        : (0.55 + favorites * 0.08).clamp(0.0, 0.95).toDouble();
    state = OutfitRecommendation(
      title: '$occasion outfit',
      score: score,
      rationale: [
        'Weather: $weather',
        'Wardrobe items: ${items.length}',
        'Favorites: $favorites',
      ],
    );
  }
}

class RecommendationScreen extends ConsumerStatefulWidget {
  const RecommendationScreen({super.key});

  @override
  ConsumerState<RecommendationScreen> createState() => _RecommendationScreenState();
}

class _RecommendationScreenState extends ConsumerState<RecommendationScreen> {
  String occasion = 'Office';
  String weather = 'Mild';

  @override
  Widget build(BuildContext context) {
    final recommendation = ref.watch(recommendationProvider);
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        SegmentedButton<String>(
          segments: const [
            ButtonSegment(value: 'Daily', icon: Icon(Icons.today), label: Text('Daily')),
            ButtonSegment(value: 'Office', icon: Icon(Icons.work), label: Text('Office')),
            ButtonSegment(value: 'Party', icon: Icon(Icons.celebration), label: Text('Party')),
          ],
          selected: {occasion},
          onSelectionChanged: (value) => setState(() => occasion = value.first),
        ),
        const SizedBox(height: 12),
        DropdownButtonFormField<String>(
          value: weather,
          decoration: const InputDecoration(
            labelText: 'Weather',
            border: OutlineInputBorder(),
          ),
          items: const [
            DropdownMenuItem(value: 'Warm', child: Text('Warm')),
            DropdownMenuItem(value: 'Mild', child: Text('Mild')),
            DropdownMenuItem(value: 'Cold', child: Text('Cold')),
            DropdownMenuItem(value: 'Rain', child: Text('Rain')),
          ],
          onChanged: (value) => setState(() => weather = value ?? weather),
        ),
        const SizedBox(height: 12),
        FilledButton.icon(
          onPressed: () => ref
              .read(recommendationProvider.notifier)
              .generate(occasion: occasion, weather: weather),
          icon: const Icon(Icons.auto_awesome),
          label: const Text('Recommend'),
        ),
        const SizedBox(height: 16),
        if (recommendation != null) _RecommendationCard(recommendation: recommendation),
      ],
    );
  }
}

class _RecommendationCard extends StatelessWidget {
  const _RecommendationCard({required this.recommendation});

  final OutfitRecommendation recommendation;

  @override
  Widget build(BuildContext context) {
    return Card(
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(8)),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                const Icon(Icons.stars),
                const SizedBox(width: 8),
                Expanded(
                  child: Text(
                    recommendation.title,
                    style: Theme.of(context).textTheme.titleLarge,
                  ),
                ),
                Text('${(recommendation.score * 100).round()}'),
              ],
            ),
            const SizedBox(height: 12),
            for (final reason in recommendation.rationale)
              Padding(
                padding: const EdgeInsets.only(bottom: 6),
                child: Row(
                  children: [
                    const Icon(Icons.check, size: 18),
                    const SizedBox(width: 8),
                    Expanded(child: Text(reason)),
                  ],
                ),
              ),
          ],
        ),
      ),
    );
  }
}

