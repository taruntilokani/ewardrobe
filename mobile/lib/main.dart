import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:hive_flutter/hive_flutter.dart';

import 'src/features/auth/auth_controller.dart';
import 'src/features/recommendations/recommendation_screen.dart';
import 'src/features/wardrobe/wardrobe_screen.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Hive.initFlutter();
  runApp(const ProviderScope(child: EWardrobeApp()));
}

class EWardrobeApp extends StatelessWidget {
  const EWardrobeApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'E-Wardrobe',
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xff1f7a6d),
          brightness: Brightness.light,
        ),
      ),
      home: const AppShell(),
    );
  }
}

class AppShell extends ConsumerStatefulWidget {
  const AppShell({super.key});

  @override
  ConsumerState<AppShell> createState() => _AppShellState();
}

class _AppShellState extends ConsumerState<AppShell> {
  int index = 0;

  @override
  Widget build(BuildContext context) {
    final authState = ref.watch(authControllerProvider);
    final pages = [
      const WardrobeScreen(),
      const RecommendationScreen(),
      _ActionListPage(
        title: 'Social',
        actions: const [
          _ActionItem(Icons.dynamic_feed, 'Feed'),
          _ActionItem(Icons.group_add, 'Following'),
          _ActionItem(Icons.favorite, 'Likes'),
        ],
      ),
      _ActionListPage(
        title: 'Market',
        actions: const [
          _ActionItem(Icons.sell, 'Sell'),
          _ActionItem(Icons.shopping_bag, 'Buy'),
          _ActionItem(Icons.event_repeat, 'Rent'),
        ],
      ),
    ];

    return Scaffold(
      appBar: AppBar(
        title: const Text('E-Wardrobe'),
        actions: [
          IconButton(
            tooltip: authState.isSignedIn ? 'Signed in' : 'Sign in',
            icon: Icon(authState.isSignedIn ? Icons.verified_user : Icons.login),
            onPressed: () => ref.read(authControllerProvider.notifier).signInDevUser(),
          ),
        ],
      ),
      body: pages[index],
      navigationBar: NavigationBar(
        selectedIndex: index,
        onDestinationSelected: (value) => setState(() => index = value),
        destinations: const [
          NavigationDestination(icon: Icon(Icons.checkroom), label: 'Wardrobe'),
          NavigationDestination(icon: Icon(Icons.auto_awesome), label: 'AI'),
          NavigationDestination(icon: Icon(Icons.people), label: 'Social'),
          NavigationDestination(icon: Icon(Icons.storefront), label: 'Market'),
        ],
      ),
    );
  }
}

class _ActionItem {
  const _ActionItem(this.icon, this.label);

  final IconData icon;
  final String label;
}

class _ActionListPage extends StatelessWidget {
  const _ActionListPage({required this.title, required this.actions});

  final String title;
  final List<_ActionItem> actions;

  @override
  Widget build(BuildContext context) {
    return ListView.separated(
      padding: const EdgeInsets.all(16),
      itemCount: actions.length + 1,
      separatorBuilder: (_, __) => const SizedBox(height: 8),
      itemBuilder: (context, index) {
        if (index == 0) {
          return Text(title, style: Theme.of(context).textTheme.headlineSmall);
        }
        final item = actions[index - 1];
        return ListTile(
          leading: Icon(item.icon),
          title: Text(item.label),
          trailing: const Icon(Icons.chevron_right),
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(8),
            side: BorderSide(color: Theme.of(context).dividerColor),
          ),
        );
      },
    );
  }
}

