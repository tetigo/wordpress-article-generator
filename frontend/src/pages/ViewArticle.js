import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, Button, Alert, Spinner } from 'react-bootstrap';
import { useParams, useNavigate } from 'react-router-dom';
import { articlesAPI } from '../services/api';

const ViewArticle = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [article, setArticle] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchArticle();
  }, [id]);

  const fetchArticle = async () => {
    try {
      setLoading(true);
      const response = await articlesAPI.getById(id);
      setArticle(response.data);
    } catch (error) {
      setError('Erro ao carregar artigo');
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('pt-BR', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  if (loading) {
    return (
      <Container className="py-5 text-center">
        <Spinner animation="border" />
        <div className="mt-2">Carregando artigo...</div>
      </Container>
    );
  }

  if (error) {
    return (
      <Container className="py-5">
        <Alert variant="danger">{error}</Alert>
        <Button variant="primary" onClick={() => navigate('/my-articles')}>
          Voltar para Meus Artigos
        </Button>
      </Container>
    );
  }

  if (!article) {
    return (
      <Container className="py-5">
        <Alert variant="warning">Artigo não encontrado</Alert>
        <Button variant="primary" onClick={() => navigate('/my-articles')}>
          Voltar para Meus Artigos
        </Button>
      </Container>
    );
  }

  return (
    <Container className="py-5">
      <Row className="mb-4">
        <Col>
          <div className="d-flex justify-content-between align-items-center">
            <h2>Visualizar Artigo</h2>
            <Button 
              variant="outline-primary" 
              onClick={() => navigate('/my-articles')}
            >
              Voltar para Meus Artigos
            </Button>
          </div>
        </Col>
      </Row>

      <Card>
        <Card.Body>
          <Row>
            <Col lg={8}>
              <h1 className="mb-3">{article.title}</h1>
              <p className="text-muted mb-4">
                <strong>Criado em:</strong> {formatDate(article.created_at)}
              </p>

              <div className="mb-4">
                <h5>Slug:</h5>
                <code className="bg-light p-2 d-block">{article.slug}</code>
              </div>

              {article.meta_description && (
                <div className="mb-4">
                  <h5>Meta Descrição:</h5>
                  <p className="bg-light p-3">{article.meta_description}</p>
                </div>
              )}

              {article.keywords && (
                <div className="mb-4">
                  <h5>Palavras-chave:</h5>
                  <p className="bg-light p-3">{article.keywords}</p>
                </div>
              )}

              <div className="mb-4">
                <h5>Conteúdo:</h5>
                <div 
                  className="article-content bg-light p-4"
                  dangerouslySetInnerHTML={{ __html: article.content }}
                />
              </div>
            </Col>

            <Col lg={4}>
              <Card className="bg-light">
                <Card.Body>
                  <h5>Informações do Artigo</h5>
                  <hr />
                  
                  <div className="mb-3">
                    <strong>Tópico:</strong><br />
                    <span className="text-muted">{article.topic}</span>
                  </div>

                  <div className="mb-3">
                    <strong>Tom:</strong><br />
                    <span className="text-muted">{article.tone}</span>
                  </div>

                  <div className="mb-3">
                    <strong>Tamanho:</strong><br />
                    <span className="text-muted">{article.size}</span>
                  </div>

                  {article.description && (
                    <div className="mb-3">
                      <strong>Descrição Original:</strong><br />
                      <span className="text-muted">{article.description}</span>
                    </div>
                  )}
                </Card.Body>
              </Card>
            </Col>
          </Row>
        </Card.Body>
      </Card>
    </Container>
  );
};

export default ViewArticle;
