import 'package:dio/dio.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../features/auth/auth_controller.dart';

final apiBaseUrlProvider = Provider<String>(
  (_) => const String.fromEnvironment(
    'API_BASE_URL',
    defaultValue: 'http://localhost:8080',
  ),
);

final apiClientProvider = Provider<ApiClient>((ref) {
  final token = ref.watch(authControllerProvider).token;
  return ApiClient(
    baseUrl: ref.watch(apiBaseUrlProvider),
    bearerToken: token,
  );
});

class ApiClient {
  ApiClient({required String baseUrl, String? bearerToken})
      : _dio = Dio(
          BaseOptions(
            baseUrl: baseUrl,
            connectTimeout: const Duration(seconds: 5),
            receiveTimeout: const Duration(seconds: 10),
            headers: {
              if (bearerToken != null) 'Authorization': 'Bearer $bearerToken',
            },
          ),
        );

  final Dio _dio;

  Future<Response<dynamic>> get(String path) => _dio.get(path);

  Future<Response<dynamic>> post(String path, Object data) => _dio.post(path, data: data);
}

