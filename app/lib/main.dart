import 'package:material_ui/material_ui.dart';

void main() {
  runApp(const EchoApp());
}

class EchoApp extends StatelessWidget {
  const EchoApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Echo',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: .fromSeed(seedColor: const Color(0xFF4A6B5D)),
        useMaterial3: true,
      ),
      home: const EchoHomePage(),
    );
  }
}

class EchoHomePage extends StatefulWidget {
  const EchoHomePage({super.key});

  @override
  State<EchoHomePage> createState() => _EchoHomePageState();
}

class _EchoHomePageState extends State<EchoHomePage> {
  int _taps = 0;

  void _recordTap() {
    setState(() {
      _taps++;
    });
  }

  @override
  Widget build(BuildContext context) {
    final textTheme = Theme.of(context).textTheme;
    final colorScheme = Theme.of(context).colorScheme;

    return Scaffold(
      appBar: AppBar(
        backgroundColor: colorScheme.inversePrimary,
        title: const Text('Echo'),
      ),
      body: SafeArea(
        child: Center(
          child: Padding(
            padding: const EdgeInsets.all(24),
            child: Column(
              mainAxisAlignment: .center,
              children: [
                Icon(
                  Icons.photo_library_outlined,
                  size: 64,
                  color: colorScheme.primary,
                ),
                const SizedBox(height: 16),
                Text(
                  'Hello from Echo',
                  style: textTheme.headlineMedium,
                  textAlign: .center,
                ),
                const SizedBox(height: 8),
                Text(
                  'Privacy-first, on-device reminiscence feed.\nWinter Week 1 hello-world build.',
                  style: textTheme.bodyLarge,
                  textAlign: .center,
                ),
                const SizedBox(height: 24),
                FilledButton.icon(
                  onPressed: _recordTap,
                  icon: const Icon(Icons.favorite_outline),
                  label: Text(_taps == 0 ? 'Test interaction' : 'Tapped $_taps'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
