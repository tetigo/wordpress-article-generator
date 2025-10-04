from abc import ABC, abstractmethod
from typing import Dict, Any
import requests
import json
from .config import settings

class LLMService(ABC):
    @abstractmethod
    async def generate_article(self, topic: str, description: str, tone: str, size: str) -> Dict[str, Any]:
        pass

class OpenAIService(LLMService):
    def __init__(self):
        # Configurar OpenRouter
        self.api_key = settings.openrouter_api_key
        self.base_url = 'https://openrouter.ai/api/v1'
        self.use_openai = True
        print("Configurado para usar OpenRouter - usando IA real")
    
    async def generate_article(self, topic: str, description: str, tone: str, size: str) -> Dict[str, Any]:
        # Se não tiver chave da OpenAI, usar fallback
        if not self.use_openai:
            return self._generate_fallback_article(topic, description, tone, size)
        
        # Mapear tamanhos para palavras
        word_counts = {
            "Curto": "500-700 palavras",
            "Médio": "800-1200 palavras", 
            "Longo": "1500-2000 palavras"
        }
        
        word_count = word_counts.get(size, "800-1200 palavras")
        
        # Mapear tons para instruções específicas
        tone_instructions = {
            "Profissional": "Use um tom profissional e técnico, adequado para ambiente corporativo",
            "Casual": "Use um tom descontraído e acessível, como uma conversa entre amigos",
            "Formal": "Use um tom formal e respeitoso, adequado para documentos oficiais",
            "Amigável": "Use um tom caloroso e acolhedor, que crie proximidade com o leitor",
            "Especialista": "Use um tom autoritário e técnico, demonstrando expertise no assunto"
        }
        
        tone_instruction = tone_instructions.get(tone, "Use um tom profissional")
        
        prompt = f"""
        Crie um artigo completo para WordPress sobre: {topic}
        
        Descrição detalhada: {description}
        
        Instruções:
        - {tone_instruction}
        - Tamanho: {word_count}
        - Formato: HTML válido para WordPress
        - Inclua título, slug, meta descrição, palavras-chave e conteúdo estruturado
        - Use headings (h1, h2, h3), parágrafos, listas quando apropriado
        - O conteúdo deve ser informativo, envolvente e otimizado para SEO
        
        Retorne no formato JSON com as seguintes chaves:
        - title: Título do artigo
        - slug: URL slug (sem espaços, hífens no lugar de espaços)
        - meta_description: Meta descrição para SEO (máximo 160 caracteres)
        - keywords: Palavras-chave separadas por vírgula
        - content: Conteúdo HTML do artigo
        """
        
        try:
            # Lista de modelos gratuitos para tentar
            models_to_try = [
                "microsoft/phi-3-mini-128k-instruct:free",
                "google/gemma-2-9b-it:free", 
                "meta-llama/llama-3.2-3b-instruct:free",
                "microsoft/phi-3-medium-128k-instruct:free"
            ]
            
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "HTTP-Referer": "http://localhost:3001",
                "X-Title": "WordPress Article Generator"
            }
            
            content = None
            last_error = None
            
            for model in models_to_try:
                try:
                    print(f"Tentando modelo: {model}")
                    
                    data = {
                        "model": model,
                        "messages": [
                            {"role": "system", "content": "Você é um especialista em criação de conteúdo para WordPress e SEO. Sempre responda em português brasileiro."},
                            {"role": "user", "content": prompt}
                        ],
                        "max_tokens": 3000,
                        "temperature": 0.7
                    }
                    
                    response = requests.post(
                        f"{self.base_url}/chat/completions",
                        headers=headers,
                        json=data,
                        timeout=60
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        content = result['choices'][0]['message']['content']
                        print(f"Sucesso com modelo: {model}")
                        break
                    else:
                        last_error = f"Erro na API: {response.status_code} - {response.text}"
                        print(f"Falha com modelo {model}: {last_error}")
                        
                except Exception as e:
                    last_error = str(e)
                    print(f"Erro com modelo {model}: {e}")
                    continue
            
            if not content:
                raise Exception(f"Nenhum modelo funcionou. Último erro: {last_error}")
            
            # Tentar extrair JSON da resposta
            import json
            import re
            
            # Procurar por JSON na resposta
            json_match = re.search(r'\{.*\}', content, re.DOTALL)
            if json_match:
                article_data = json.loads(json_match.group())
            else:
                # Se não encontrar JSON, criar estrutura básica
                article_data = {
                    "title": topic,
                    "slug": topic.lower().replace(" ", "-").replace("ç", "c").replace("ã", "a").replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u"),
                    "meta_description": f"Artigo sobre {topic}",
                    "keywords": topic.replace(" ", ", "),
                    "content": content
                }
            
            return article_data
            
        except Exception as e:
            raise Exception(f"Erro ao gerar artigo: {str(e)}")
    
    def _generate_fallback_article(self, topic: str, description: str, tone: str, size: str) -> Dict[str, Any]:
        """Gera um artigo de exemplo quando a chave da OpenAI não está configurada"""
        import re
        
        # Gerar slug
        slug = re.sub(r'[^\w\s-]', '', topic.lower())
        slug = re.sub(r'[-\s]+', '-', slug)
        
        # Gerar conteúdo mais realista baseado no tópico
        content = f"""
        <h1>{topic}</h1>
        
        <p>Este é um artigo gerado automaticamente sobre <strong>{topic}</strong>. 
        O sistema de geração de artigos WordPress com IA criou este conteúdo para demonstrar suas capacidades.</p>
        
        <h2>Introdução</h2>
        <p>{description}</p>
        
        <p>Neste artigo, exploraremos os principais aspectos relacionados a <strong>{topic}</strong>, 
        fornecendo informações valiosas e insights práticos para nossos leitores.</p>
        
        <h2>Principais Características</h2>
        <p>O tópico <strong>{topic}</strong> apresenta diversas características importantes que merecem atenção:</p>
        
        <ul>
            <li><strong>Relevância:</strong> Um tema atual e importante no contexto atual</li>
            <li><strong>Aplicação Prática:</strong> Conhecimento que pode ser aplicado no dia a dia</li>
            <li><strong>Complexidade:</strong> Um assunto que requer análise detalhada</li>
            <li><strong>Impacto:</strong> Potencial para gerar mudanças positivas</li>
        </ul>
        
        <h2>Desenvolvimento Detalhado</h2>
        <p>Para compreender melhor <strong>{topic}</strong>, é essencial analisar os seguintes aspectos:</p>
        
        <h3>1. Contexto Histórico</h3>
        <p>O desenvolvimento deste tema ao longo do tempo tem sido fundamental para sua compreensão atual. 
        A evolução das práticas e conceitos relacionados a <strong>{topic}</strong> demonstra a importância 
        de manter-se atualizado com as tendências e mudanças do mercado.</p>
        
        <h3>2. Aplicações Práticas</h3>
        <p>Na prática, <strong>{topic}</strong> pode ser aplicado de diversas formas. Algumas das principais 
        aplicações incluem:</p>
        
        <ul>
            <li>Implementação de estratégias eficazes</li>
            <li>Otimização de processos existentes</li>
            <li>Desenvolvimento de novas abordagens</li>
            <li>Melhoria contínua de resultados</li>
        </ul>
        
        <h3>3. Benefícios e Vantagens</h3>
        <p>Os benefícios de se trabalhar com <strong>{topic}</strong> são numerosos e incluem:</p>
        
        <ul>
            <li>Maior eficiência operacional</li>
            <li>Redução de custos</li>
            <li>Melhoria na qualidade dos resultados</li>
            <li>Vantagem competitiva no mercado</li>
        </ul>
        
        <h2>Considerações Importantes</h2>
        <p>Ao implementar estratégias relacionadas a <strong>{topic}</strong>, é importante considerar:</p>
        
        <ul>
            <li><strong>Tom do Artigo:</strong> {tone}</li>
            <li><strong>Tamanho do Conteúdo:</strong> {size}</li>
            <li><strong>Público-Alvo:</strong> Profissionais interessados no tema</li>
            <li><strong>Objetivo:</strong> Fornecer informações valiosas e práticas</li>
        </ul>
        
        <h2>Conclusão</h2>
        <p>Em resumo, <strong>{topic}</strong> representa uma área de grande importância e potencial. 
        Este artigo demonstra como o sistema de geração de artigos WordPress com IA pode criar 
        conteúdo relevante e estruturado automaticamente.</p>
        
        <p>Para obter conteúdo ainda mais personalizado e específico, configure sua chave da OpenAI 
        no sistema para aproveitar ao máximo as capacidades de inteligência artificial.</p>
        
        <div style="background-color: #f8f9fa; padding: 15px; border-left: 4px solid #007bff; margin: 20px 0;">
            <p><strong>Nota:</strong> Este artigo foi gerado automaticamente pelo sistema de geração de artigos WordPress com IA. 
            É um exemplo de como a tecnologia pode criar conteúdo estruturado e relevante para blogs e sites.</p>
        </div>
        """
        
        return {
            "title": topic,
            "slug": slug,
            "meta_description": f"Artigo completo sobre {topic} - {description[:100]}... Descubra insights valiosos e aplicações práticas.",
            "keywords": f"{topic}, artigo, blog, {tone.lower()}, {size.lower()}, WordPress, IA, conteúdo automático",
            "content": content.strip()
        }

# Factory para criar instância do serviço
def get_llm_service() -> LLMService:
    return OpenAIService()
