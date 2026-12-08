import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:echo/main.dart';

void main() {
  testWidgets('Echo hello-world smoke test', (WidgetTester tester) async {
    await tester.pumpWidget(const EchoApp());

    expect(find.text('Hello from Echo'), findsOneWidget);
    expect(find.text('Test interaction'), findsOneWidget);

    await tester.tap(find.byType(FilledButton));
    await tester.pump();

    expect(find.text('Tapped 1'), findsOneWidget);
  });
}
