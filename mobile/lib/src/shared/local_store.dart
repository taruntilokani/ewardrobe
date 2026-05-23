import 'package:hive_flutter/hive_flutter.dart';

class LocalStore {
  static const wardrobeBox = 'wardrobe';
  static const queueBox = 'offline_queue';

  Future<Box<dynamic>> openWardrobe() => Hive.openBox<dynamic>(wardrobeBox);

  Future<Box<dynamic>> openQueue() => Hive.openBox<dynamic>(queueBox);
}

