# Sistema de Recomendação de Filmes

Aplicação web desenvolvida em Python com Streamlit para recomendar filmes usando filtragem colaborativa baseada em usuários.

## Técnicas utilizadas
- Pandas
- Scikit-learn
- Similaridade do cosseno
- Filtragem colaborativa user-user
- Streamlit

## Funcionalidades
- Seleção de usuário
- Geração de recomendações personalizadas
- Visualização dos filmes já avaliados
- Score de recomendação

## Como executar localmente
```bash
pip install -r requirements.txt
streamlit run app.py

## Como o sistema funciona
Este projeto implementa um sistema de recomendação de filmes com filtragem colaborativa baseada em usuários.

A lógica segue estas etapas:

1. Construção da matriz usuário-filme
  - Linhas representam usuários
  - Colunas representam filmes
  - Valores representam notas atribuídas
2. Preenchimento de valores ausentes com zero
  - Filmes não avaliados recebem valor 0 na matriz de interação
3. Cálculo de similaridade entre usuários
  - Foi utilizada a similaridade do cosseno
  - Usuários com padrões de avaliação parecidos apresentam maior proximidade vetorial
4. Seleção dos usuários mais similares
  - Para um usuário-alvo, são escolhidos os usuários com maior similaridade
5. Cálculo da recomendação ponderada
  - As notas dos usuários similares são ponderadas pelo grau de similaridade
  - Os filmes ainda não vistos pelo usuário-alvo recebem um score estimado
6. Geração do ranking final
  - Os filmes com maior score previsto são retornados como recomendação

### Fórmula da Similaridade do Cosseno

A similaridade entre dois usuários é calculada usando o produto escalar entre seus vetores de avaliação:

\[
similaridade(A,B) = \frac{A \cdot B}{||A|| \; ||B||}
\]

Onde:

- **A** = vetor de avaliações do usuário A  
- **B** = vetor de avaliações do usuário B  
- O numerador representa o **produto escalar**  
- O denominador normaliza pela magnitude dos vetores



## Limitações do modelo

- Problema de cold start para usuários sem histórico
- Usuários com poucas avaliações podem gerar recomendações menos robustas
- Preenchimento com zero pode introduzir viés, pois “não avaliou” não é igual a “não gostou”
- O modelo não considera conteúdo do filme, apenas comportamento de usuários
