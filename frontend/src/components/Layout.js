import React from 'react';
import { Navbar, Nav, Container } from 'react-bootstrap';
import { useAuth } from '../contexts/AuthContext';
import { useNavigate, useLocation } from 'react-router-dom';

const Layout = ({ children }) => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  const isActive = (path) => {
    return location.pathname === path;
  };

  return (
    <>
      <Navbar bg="dark" variant="dark" expand="lg">
        <Container>
          <Navbar.Brand href="/">Gerador de Artigos</Navbar.Brand>
          <Navbar.Toggle aria-controls="basic-navbar-nav" />
          <Navbar.Collapse id="basic-navbar-nav">
            <Nav className="me-auto">
              <Nav.Link 
                href="/" 
                className={isActive('/') ? 'active' : ''}
              >
                Home
              </Nav.Link>
              {user && (
                <>
                  <Nav.Link 
                    href="/generate" 
                    className={isActive('/generate') ? 'active' : ''}
                  >
                    Gerar Artigo
                  </Nav.Link>
                  <Nav.Link 
                    href="/my-articles" 
                    className={isActive('/my-articles') ? 'active' : ''}
                  >
                    Meus Artigos
                  </Nav.Link>
                </>
              )}
            </Nav>
            <Nav>
              {user ? (
                <Nav.Link onClick={handleLogout}>Sair</Nav.Link>
              ) : (
                <>
                  <Nav.Link href="/login">Login</Nav.Link>
                  <Nav.Link href="/register">Registrar</Nav.Link>
                </>
              )}
            </Nav>
          </Navbar.Collapse>
        </Container>
      </Navbar>
      <main>
        {children}
      </main>
    </>
  );
};

export default Layout;
