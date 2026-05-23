import 'package:flutter_riverpod/flutter_riverpod.dart';

final authControllerProvider = StateNotifierProvider<AuthController, AuthState>(
  (ref) => AuthController(),
);

class AuthState {
  const AuthState({this.token, this.email});

  final String? token;
  final String? email;

  bool get isSignedIn => token != null;
}

class AuthController extends StateNotifier<AuthState> {
  AuthController() : super(const AuthState());

  void signInDevUser() {
    state = const AuthState(
      token: 'dev:demo:user,marketplace_seller',
      email: 'demo@example.com',
    );
  }

  void signOut() {
    state = const AuthState();
  }
}

