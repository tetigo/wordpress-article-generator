import React from 'react';
import { Navigate, Route, BrowserRouter as Router, Routes } from 'react-router-dom';
import Layout from './components/Layout';
import { AuthProvider, useAuth } from './contexts/AuthContext';
import GenerateArticle from './pages/GenerateArticle';
import Home from './pages/Home';
import Login from './pages/Login';
import MyArticles from './pages/MyArticles';
import Register from './pages/Register';
import ViewArticle from './pages/ViewArticle';

// Componente para rotas protegidas
const ProtectedRoute = ({ children }) => {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <div className="d-flex justify-content-center align-items-center" style={{ height: '100vh' }}>
        <div className="spinner-border" role="status">
          <span className="visually-hidden">Carregando...</span>
        </div>
      </div>
    );
  }

  return user ? children : <Navigate to="/login" />;
};

// Componente para rotas públicas (quando já logado)
const PublicRoute = ({ children }) => {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <div className="d-flex justify-content-center align-items-center" style={{ height: '100vh' }}>
        <div className="spinner-border" role="status">
          <span className="visually-hidden">Carregando...</span>
        </div>
      </div>
    );
  }

  return user ? <Navigate to="/generate" /> : children;
};

function App() {
  return (
    <AuthProvider>
      <Router>
        <Layout>
          <Routes>
            <Route path="/" element={<Home />} />

            <Route
              path="/login"
              element={
                <PublicRoute>
                  <Login />
                </PublicRoute>
              }
            />

            <Route
              path="/register"
              element={
                <PublicRoute>
                  <Register />
                </PublicRoute>
              }
            />

            <Route
              path="/generate"
              element={
                <ProtectedRoute>
                  <GenerateArticle />
                </ProtectedRoute>
              }
            />

            <Route
              path="/my-articles"
              element={
                <ProtectedRoute>
                  <MyArticles />
                </ProtectedRoute>
              }
            />

            <Route
              path="/article/:id"
              element={
                <ProtectedRoute>
                  <ViewArticle />
                </ProtectedRoute>
              }
            />
          </Routes>
        </Layout>
      </Router>
    </AuthProvider>
  );
}

export default App;
