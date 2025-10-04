import React from 'react';
import { Container, Row, Col, Card, Button } from 'react-bootstrap';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';

const Home = () => {
  const navigate = useNavigate();
  const { user } = useAuth();

  const handleStartClick = () => {
    if (user) {
      navigate('/generate');
    } else {
      navigate('/register');
    }
  };

  const handleLoginClick = () => {
    navigate('/login');
  };

  return (
    <Container className="py-5">
      <Row className="text-center mb-5">
        <Col>
          <h1 className="display-4 mb-4">Gerador de Artigos WordPress com IA</h1>
          <p className="lead mb-4">
            Crie artigos de alta qualidade para seu blog WordPress usando inteligência artificial. 
            Economize tempo e mantenha a consistência em seu conteúdo.
          </p>
          <div className="d-flex justify-content-center gap-3">
            <Button 
              variant="primary" 
              size="lg" 
              onClick={handleStartClick}
            >
              Começar Agora
            </Button>
            {!user && (
              <Button 
                variant="outline-primary" 
                size="lg" 
                onClick={handleLoginClick}
              >
                Fazer Login
              </Button>
            )}
          </div>
        </Col>
      </Row>

      <Row className="mt-5">
        <Col md={4} className="mb-4">
          <Card className="h-100 feature-card">
            <Card.Body className="text-center">
              <div className="mb-3">
                <i className="fas fa-brain fa-3x text-primary"></i>
              </div>
              <Card.Title>Geração Inteligente</Card.Title>
              <Card.Text>
                Utilize a poderosa API da OpenAI para gerar artigos relevantes e bem estruturados.
              </Card.Text>
            </Card.Body>
          </Card>
        </Col>
        
        <Col md={4} className="mb-4">
          <Card className="h-100 feature-card">
            <Card.Body className="text-center">
              <div className="mb-3">
                <i className="fas fa-cogs fa-3x text-primary"></i>
              </div>
              <Card.Title>Personalização</Card.Title>
              <Card.Text>
                Personalize o estilo, tom e formato dos artigos de acordo com suas necessidades.
              </Card.Text>
            </Card.Body>
          </Card>
        </Col>
        
        <Col md={4} className="mb-4">
          <Card className="h-100 feature-card">
            <Card.Body className="text-center">
              <div className="mb-3">
                <i className="fas fa-folder-open fa-3x text-primary"></i>
              </div>
              <Card.Title>Gerenciamento</Card.Title>
              <Card.Text>
                Mantenha todos os seus artigos organizados e acessíveis em um só lugar.
              </Card.Text>
            </Card.Body>
          </Card>
        </Col>
      </Row>
    </Container>
  );
};

export default Home;
