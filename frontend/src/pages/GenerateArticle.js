import React, { useState } from 'react';
import { Container, Row, Col, Card, Form, Button, Alert, Spinner } from 'react-bootstrap';
import { useNavigate } from 'react-router-dom';
import { articlesAPI } from '../services/api';

const GenerateArticle = () => {
  const [formData, setFormData] = useState({
    topic: '',
    description: '',
    tone: 'Profissional',
    size: 'Médio (800-1200 palavras)'
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  
  const navigate = useNavigate();

  const toneOptions = [
    'Profissional',
    'Casual', 
    'Formal',
    'Amigável',
    'Especialista'
  ];

  const sizeOptions = [
    'Curto (500-700 palavras)',
    'Médio (800-1200 palavras)',
    'Longo (1500-2000 palavras)'
  ];

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      // Mapear tamanho para formato esperado pelo backend
      const sizeMap = {
        'Curto (500-700 palavras)': 'Curto',
        'Médio (800-1200 palavras)': 'Médio',
        'Longo (1500-2000 palavras)': 'Longo'
      };

      const articleData = {
        ...formData,
        size: sizeMap[formData.size] || 'Médio'
      };

      const response = await articlesAPI.generate(articleData);
      navigate(`/article/${response.data.id}`);
    } catch (error) {
      setError(error.response?.data?.detail || 'Erro ao gerar artigo');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container className="py-5">
      <Row className="justify-content-center">
        <Col lg={8}>
          <Card>
            <Card.Body>
              <h2 className="text-center mb-4">Gerar Artigo</h2>
              
              {error && <Alert variant="danger">{error}</Alert>}
              
              <Form onSubmit={handleSubmit}>
                <Form.Group className="mb-4">
                  <Form.Label>Tópico do Artigo</Form.Label>
                  <Form.Control
                    type="text"
                    name="topic"
                    value={formData.topic}
                    onChange={handleChange}
                    placeholder="Ex: Como fazer marketing digital para pequenas empresas"
                    required
                  />
                  <Form.Text className="text-muted">
                    Digite um tópico específico para o seu artigo
                  </Form.Text>
                </Form.Group>

                <Form.Group className="mb-4">
                  <Form.Label>Descrição</Form.Label>
                  <Form.Control
                    as="textarea"
                    rows={4}
                    name="description"
                    value={formData.description}
                    onChange={handleChange}
                    placeholder="Descreva detalhadamente o que você quer que o artigo aborde, incluindo pontos específicos, exemplos desejados, etc."
                    required
                  />
                  <Form.Text className="text-muted">
                    Quanto mais detalhada a descrição, melhor será o resultado
                  </Form.Text>
                </Form.Group>

                <Row>
                  <Col md={6}>
                    <Form.Group className="mb-4">
                      <Form.Label>Tom do Artigo</Form.Label>
                      <Form.Select
                        name="tone"
                        value={formData.tone}
                        onChange={handleChange}
                        required
                      >
                        {toneOptions.map(tone => (
                          <option key={tone} value={tone}>{tone}</option>
                        ))}
                      </Form.Select>
                      <Form.Text className="text-muted">
                        Escolha o tom que melhor se adequa ao seu público
                      </Form.Text>
                    </Form.Group>
                  </Col>

                  <Col md={6}>
                    <Form.Group className="mb-4">
                      <Form.Label>Tamanho do Artigo</Form.Label>
                      <Form.Select
                        name="size"
                        value={formData.size}
                        onChange={handleChange}
                        required
                      >
                        {sizeOptions.map(size => (
                          <option key={size} value={size}>{size}</option>
                        ))}
                      </Form.Select>
                      <Form.Text className="text-muted">
                        Escolha o tamanho ideal para o seu conteúdo
                      </Form.Text>
                    </Form.Group>
                  </Col>
                </Row>

                <div className="text-center">
                  <Button 
                    variant="primary" 
                    type="submit" 
                    size="lg"
                    disabled={loading}
                  >
                    {loading ? (
                      <>
                        <Spinner animation="border" size="sm" className="me-2" />
                        Gerando Artigo...
                      </>
                    ) : (
                      'Gerar e Salvar Artigo'
                    )}
                  </Button>
                </div>
              </Form>
            </Card.Body>
          </Card>
        </Col>
      </Row>
    </Container>
  );
};

export default GenerateArticle;
