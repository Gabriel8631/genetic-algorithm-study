# genetic-algorithm-study
Implementações e estudos sobre Algoritmos Genéticos para resolução de problemas de otimização
Estudo de Algoritmos Genéticos
Este repositório é dedicado ao estudo e implementação de Algoritmos Genéticos (AG), uma técnica de busca inspirada na teoria da evolução biológica de Charles Darwin.
O que é um Algoritmo Genético?
Algoritmos Genéticos são métodos de otimização que simulam o processo de seleção natural para encontrar soluções para problemas complexos. O ciclo básico consiste em:População Inicial: Criamos várias soluções aleatórias.
Fitness (Aptidão): Avaliamos quão boa é cada solução.
Seleção: Escolhemos os melhores indivíduos para "procriar".
Crossover (Cruzamento): Combinamos características de dois pais para gerar filhos.
Mutação: Alteramos pequenas partes dos filhos aleatoriamente para manter a diversidade.
A função de fitness usada no primeiro exemplo é simples:$$f(x) = \text{quantidade de caracteres corretos} Estrutura do Projetosrc/: Contém o código-fonte principal.main.py: Um exemplo clássico que "evolui" uma frase aleatória até chegar em "ALGORITMO GENETICO".
Como Executar: Para rodar o exemplo de evolução de frases, você precisa ter o Python instalado e executar:Bashpython src/main.py
