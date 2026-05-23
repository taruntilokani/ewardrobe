# E-Wardrobe Mobile

This directory contains the Flutter application code for the mobile client. The current environment does not include the Flutter CLI, so generated Android and iOS wrapper folders are intentionally not checked in from this session.

Initialize platform wrappers on a machine with Flutter installed:

```bash
flutter create . --platforms=android,ios
flutter pub get
flutter run --dart-define=API_BASE_URL=http://localhost:8080
```

The app uses Riverpod for state, Dio for API access, Hive for local/offline storage hooks, and Image Picker for compressed camera uploads.
