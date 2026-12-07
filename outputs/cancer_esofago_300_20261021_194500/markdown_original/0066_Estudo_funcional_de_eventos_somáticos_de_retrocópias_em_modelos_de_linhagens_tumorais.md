# 0066_Estudo_funcional_de_eventos_somáticos_de_retrocópias_em_modelos_de_linhagens_tumorais

## Página 1

**UNIVERSIDADE DE SÃO PAULO**

**PROGRAMA INTERUNIDADES DE PÓS-GRADUAÇÃO EM BIOINFORMÁTICA**

**MARIA VITÓRIA LIMA OLIVEIRA**

# **Estudo funcional de eventos somáticos** **de retrocópias em modelos de** **linhagens tumorais**

O presente trabalho foi realizado com apoio da Coordenação de Aperfeiçoamento de Pessoal de

Nível Superior - Brasil (CAPES) - Código de Financiamento 001.

**São Paulo**

**2024**

--- end of page=0 ---
## Página 2

MARIA VITÓRIA LIMA OLIVEIRA

**Estudo funcional de eventos somáticos de retrocópias em modelos de linhagens tumorais**

**Versão Corrigida**

Dissertação apresentada ao Programa Interunidades de
Pós-Graduação em Bionformática da Universidade de São
Paulo para obtenção do título de Mestre em Ciências.

Área de Concentração: Bioinformática
Orientador: Prof. Dr. Pedro A. F. Galante
Hospital Sírio-Libanês

São Paulo

2024

1

--- end of page=1 ---
## Página 3

Autorizo a reprodução e divulgação total ou parcial deste trabalho, por qualquer meio
convencional ou eletronico, para fins de estudo e pesquisa, desde que citada a fonte.

Ficha Catalográfica elaborada eletronicamente pelo autor, utilizando o
programa desenvolvido pela Seção Técnica de Informática do ICMC/USP e
adaptado para a Divisão de Biblioteca e Documentação do Conjunto das Químicas da USP

```
O48e

```

```
Oliveira, Maria Vitória Lima
Estudo funcional de eventos somáticos de
retrocópias em modelos de linhagens tumorais /
Maria Vitória Lima Oliveira. - São Paulo, 2024.
81 p.

Dissertação (mestrado) - Programa Interunidades de
Pós-Graduação em Bioinformática - USP, .
Orientador: Galante, Pedro A. F.

1. Bioinformática. 2. Câncer. 3. Genômica. 4.
Elementos móveis. 5. Retrocópias. I. T. II. Galante,
Pedro A. F., orientador.

```

--- end of page=2 ---
## Página 4

##### AGRADECIMENTOS

​ Primeiramente, agradeço ao meu orientador, Dr. Pedro Galante, por acreditar

em mim e me proporcionar a oportunidade de aprender tanto com o melhor grupo

de pesquisa em Bioinformática, dentro de instituições de pesquisa de ponta e com

um grupo tão acolhedor.

Agradeço à USP, à UFSCar e ao Instituto de Ensino e Pesquisa do Hospital

Sírio-Libanês, onde pude desenvolver minha formação e pesquisa, que me

forneceram a infraestrutura e o contato com pesquisadores e colegas que

incentivaram e colaboraram para o meu desenvolvimento acadêmico.

Agradeço aos meus colegas de laboratório e pesquisa, Nathália, Fernanda,

Raphael, Helena, Gabriela, Ramon, Lucas e todos os outros, que sempre estavam

dispostos a me ajudar e ensinar, além de me acompanharem ao longo dessa

jornada.

Agradeço ao meu companheiro de vida, Luiz Décio, que esteve comigo por

todos esses anos, me apoiando incondicionalmente em todas as escolhas e

caminhos que segui. Agradeço também à sua família, que me acolheu como filha e

irmã.

Agradeço aos meus irmãos, Clara e Lucas, pelo companheirismo,

compreensão e por sempre me ouvirem; vocês são meus grandes exemplos de

profissionais e intelecto.

Por fim, agradeço àqueles que, sem os quais, nada disso seria possível. Pai e

mãe, obrigada por me incentivarem a sempre lutar pelo melhor, por me darem toda

a estrutura e apoio necessário para percorrer o caminho que eu queria seguir, de

forma incondicional e infinita. Obrigada pela paciência e compreensão. Família, amo

vocês e a vocês dedico todo o meu sucesso.

3

--- end of page=3 ---
## Página 5

### **RESUMO**

Oliveira, M.V.L. Estudo funcional de eventos somáticos de retrocópias em modelos de
linhagens tumorais. 2024. Dissertação de Mestrado – Programa de Pós-Graduação
Interunidades em Bioinformática, Universidade de São Paulo, São Paulo.

Definido como um grupo de doenças caracterizadas pelo crescimento celular

anormal e descontrolado, o câncer é causado primariamente pelo acúmulo de

mutações genéticas e/ou mudanças epigenéticas que conferem à célula, até então

normal, uma vantagem seletiva, levando-a a um crescimento preferencial de seus

clones. Diante da revolução da genômica e o desenvolvimento de novas técnicas de

sequenciamento de DNA e análise genética, alavancados pelo término do

sequenciamento do Projeto Genoma Humano em 2003, tornou-se possível o

sequenciamento de genomas tumorais completos e a posterior caracterização de

parte das mutações geralmente associadas a tumorigênese. Neste contexto, o

projeto Cancer Cell Line Encyclopedia (CCLE) disponibilizou o sequenciamentos do

genoma completo e transcriptoma de centenas de linhagens celulares derivadas de

tumores primários distintos, modelos que oferecem um material rico para o estudo

de características genéticas complexas do câncer, incluindo aquelas nunca ou

pouco caracterizadas como as variações estruturais envolvendo retrocópias. As

retrocópias são duplicatas gênicas geradas por retrotransposição de moléculas de

mRNA capturadas pela maquinaria de LINE1. Recentemente, o nosso grupo (e

outros) mostraram que esse processo de retroduplicação pode ocorrer de maneira

somática em cânceres, porém há poucas evidências sobre a extensão e

funcionalidade de tais eventos para a origem e manutenção do câncer. Neste

projeto, utilizamos dados de sequenciamento de 329 linhagens celulares de 22 tipos

tumorais disponíveis no CCLE para investigar a ocorrência e o papel das inserções _de_

_novo_ de retrocópias (retroCNVs) na tumorigênese. Nossos resultados mostraram 379

retroCNVs, os quais foram caracterizados quanto à densidade por cromossomo,

contexto genômico (intrônicos, exônicos ou intergênicos) de inserção, regulação do

transcriptoma tumoral e associação com vias moleculares. Por fim, quatro eventos

foram selecionados para validação experimental em laboratório. Em resumo, nossos

resultados originais contribuem para se conhecer mais e melhor o papel das

4

--- end of page=4 ---
## Página 6

inserções somáticas de retrocópias na carcinogênese, algo ainda muito pouco

explorado e conhecido.

Palavras-chave: Bioinformática, Câncer, Genômica, Elementos móveis, Retrocópias.

5

--- end of page=5 ---
## Página 7

### **ABSTRACT**

Oliveira, M.V.L. Functional study of somatic retrocopy events in tumor lineage models.
2024. Master's Dissertation – Interunit Graduate Program in Bioinformatics, University
of São Paulo, São Paulo.

Defined as a group of diseases characterized by abnormal and uncontrolled cell

growth, cancer is primarily caused by the accumulation of genetic mutations and

epigenetic changes that confer to the cell, until then still normal, a selective

advantage, leading to preferential growth of its clones. With the genomics revolution

and development of advanced DNA sequencing and genetic analysis techniques,

propelled by the completion of the Human Genome Project in 2003, it became

possible to sequence entire tumor genomes and subsequently characterize some

mutations commonly associated with tumorigenesis. In this context, the CCLE

project (Cancer Cell Line Encyclopedia) made available the complete genome and

transcriptome sequencing of hundreds of cell lines derived from different primary

tumors, models that offer rich material for studying the complex genetic

characteristics of cancer, including those that are rarely or not well characterized,

such as structural variations involving somatic retrocopies. Retrocopies are gene

duplicates generated by the retrotransposition of mRNA molecules captured by the

LINE1 machinery. Recently, our group (and others) showed that this retroduplication

process can occur somatically in cancers, however, there is little evidence on the

extent and functionality of such events in tumors' origin and maintenance. In this

project, we used sequencing data from 329 cell lines across 22 tumor types to

investigate the occurrence and possible role of de novo retrocopy insertions

(retroCNVs) in tumorigenesis. Our results identified 379 retroCNVs, which were

characterized by chromosomal density, genomic insertion context (intronic, exonic,

or intergenic), regulation of the tumor transcriptome, and association with molecular

pathways. Finally, 4 events were selected for laboratory experimental validation. In

summary, our original findings contribute to a better understanding of the role of

somatic retrocopy insertions in carcinogenesis, a field still largely unexplored and

unknown.

Keywords: Bioinformatics, Cancer, Genomics, Mobile elements, Retrocopies.

6

--- end of page=6 ---
## Página 8

### **LISTA DE FIGURAS**

Figura 1: O modelo de retrotransposição de L1 18

Figura 2: Fluxo da informação na retrotransposição de mRNAs 20

Figura 3: Esquema representando a metodologia resumida do projeto 29

Figura 4: Esquema representando um par de reads gerados a partir do sequenciamento do ponto de
inserção de uma retrocópia 30

Figura 5: Esquema representando um par de splitted reads alinhados no genome de referência 31

Figura 6: Cobertura do sequenciamento de genoma completo das linhagens celulares, de acordo com o
tecido (nomenclatura do TCGA) 37

Figura 7: Distribuição de linhagens tumorais e suas retrocópias não fixadas por tecido 39

Figura 8: RetroCNVs somáticas e polimórficas 40

Figura 9: Densidade de inserções de retrocópias por cromossomo 42

Figura 10: Frequência de inserções de retrocópias somáticas de acordo com a região genômica 43

Figura 11: Número de retroCNVs por linhagem, segundo agrupamento de origem tumoral 44

Figura 12: Frequência de linhagens com pelo menos um evento detectado no sideRETRO, segundo
agrupamento de origem tumoral 45

Figura 13: Comparação do perfil de expressão gênica de todos os genes de um tecido e os genes
parentais relacionados a seus eventos 47

Figura 14: Representação gráfica da similaridade dos termos GO considerando a lista de genes parentais
de eventos somáticos 48

Figura 15: Representação gráfica das representatividade dos Termos GO considerando a lista de genes
parentais de eventos somáticos 50

Figura 16: Comparação do perfil de expressão gênica de todos os genes de um tecido e os genes
hospedeiros relacionados a seus eventos 51

Figura 17: Expressão gênica de linhagens com e sem eventos de retroCNVs 52

Figura 18: Fluxo de seleção de amostras e eventos para validação 53

Figura 19: Representação do gene hospedeiro da linhagem ZR751 e os reads alinhados no ponto de
inserção 54

Figura 20: Representação do evento de validação da linhagem ZR751 e dos primers desenhados 55

Figura 21: Representação do gene parental, no cromossomo 12, do evento de validação da linhagem
ZR751 55

7

--- end of page=7 ---
## Página 9

Figura 22: Eletroferograma do Sequenciamento de Sanger do evento 1, do amplicon gerado pela PCR
utilizando os primers F_ref_1 e R_rec_1 56

Figura 23: Alinhamento no BLAT do Sequenciamento Sanger do evento 1, utilizando os primers F_ref_1 e
R_rec_1, sequenciado a partir do primer forward 57

Figura 24: Alinhamento no BLAT do Sequenciamento Sanger do evento 1, utilizando os primers F_ref_1 e
R_rec_1, sequenciado a partir do primer reverse 57

Figura 25: Representação do gene parental, no cromossomo 5, dos eventos de validação da linhagem
HCC1954 58

Figura 26: Zoom dos últimos dois éxons do gene RACK1, com a representação do alinhamento
suplementar do splitted read de cada evento da linhagem HCC1954 58

Figura 27: Representação da estrutura do cromossomo 8 da linhagem HCC1954, entre as regiões
110.510.000 - 111.800.000 nt 59

Figura 28: Representação da estratégia de primers utilizada na amplificação dos eventos da linhagem
HCC1954 60

Figura 29: Resultado do sequenciamento de Sanger do produto de amplificação da segunda estratégia
(primer forward ancorado na retrocópia e o reverse ancorado na sequência referência), do evento 2,
utilizando o primer forward da reação 61

Figura 30: Resultado do sequenciamento de Sanger do produto de amplificação da segunda estratégia
(primer forward ancorado na retrocópia e o reverse ancorado na sequência referência), do evento 2,
utilizando o primer reverse da reação 62

Figura 31: Resultado do sequenciamento de Sanger do produto de amplificação da segunda estratégia
(primer forward ancorado na retrocópia e o reverse ancorado na sequência referência), do evento 3,
utilizando o primer forward da reação 63

Figura 32: Resultado do sequenciamento de Sanger do produto de amplificação da segunda estratégia
(primer forward ancorado na retrocópia e o reverse ancorado na sequência referência), do evento 3,
utilizando o primer reverse da reação 64

Figura 33: Resultado do sequenciamento de Sanger do produto de amplificação da segunda estratégia
(primer forward ancorado na retrocópia e o reverse ancorado na sequência referência), do evento 4,
utilizando o primer forward (F_ref_4) da reação 65

Figura 34: Resultado do sequenciamento de Sanger do produto de amplificação da segunda estratégia
(primer forward ancorado na retrocópia e o reverse ancorado na sequência referência), do evento 4,
utilizando o primer reverse (F_rec_4) da reação 66

8

--- end of page=8 ---
## Página 10

### **LISTA DE TABELAS**

Tabela 1: Dados de WGS separados por linhagens 36

Tabela 2: Resultados referentes à comparação entre número de retroCNVs por linhagem e número de
inserções de novo de L1, segundo o MELT 46

Tabela 3: Dados complementares dos eventos validados em laboratório 54

9

--- end of page=9 ---
## Página 11

### **SUMÁRIO**

**INTRODUÇÃO​** **10**
1.1 Câncer: uma visão geral de um conjunto de diversas doenças.​ 11
1.2 Variações Pontuais (SNVs) e sua Relevância no Câncer​ 13
1.3 Estudando variações estruturais em tumores malignos.​ 14
1.4 A revolução da genômica e do sequenciamento de segunda geração.​ 14
1.5 Elementos Móveis: descoberta, classificação e funcionalidade.​ 17
1.6 Retrocópias de mRNAs ou pseudogenes processados: descoberta e características
gerais.​ 19
1.7 Retrocópias fixadas.​ 21
1.8 Retrocópias polimórficas e somáticas​ 22
1.9 O desenvolvimento e a evolução da Bioinformática e algoritmos computacionais.​ 23
1.10 Linhagens celulares​ 25
1.11 A base de dados Cancer Cell Line Encyclopedia (CCLE)​ 26
**OBJETIVOS** **​** **27**
2.1 Objetivo geral​ 27
2.2 Objetivos específicos​ 27
**MATERIAIS E MÉTODOS​** **28**
3.1 Dados públicos​ 28
3.2 Alinhamento dos arquivos FASTA​ 28
3.3 Identificação de retrocópias utilizando a ferramenta sideRETRO​ 28
3.4 Análise de expressão gênica​ 32
3.5 Seleção de linhagens celulares e eventos de retrotranscrição​ 32
3.6 Desenho de primers para validação dos eventos somáticos de retroCNVs​ 33
3.7 Cultura celular​ 33
3.8 Extração de DNA​ 33
3.9 PCR​ 34
3.10 Sequenciamento Sanger​ 34
**RESULTADOS E DISCUSSÃO** **​** **35**
4.1 Análise inicial dos WGS das 329 linhagens celulares.​ 35
4.2 Buscando por retroCNVs em 321 genomas de linhagens celulares.​ 38
4.3 Investigando certas características das retroCNVs somáticas​ 41
4.4 Relacionando os eventos de retroCNVs com atividade da linhagem L1​ 45
4.5 Investigando os genes parentais de eventos somáticos​ 47
4.6 Investigando os genes host de eventos somáticos​ 50
4.7 Validação dos eventos de retroCNVs em linhagens celulares​ 52
**CONCLUSÕES** **​** **68**
**REFERÊNCIAS** **​** **70**
**APÊNDICES​** **75**

10

--- end of page=10 ---
## Página 12

## INTRODUÇÃO

**1.1 Câncer: uma visão geral de um conjunto de diversas doenças.**

O câncer representa um dos mais significativos desafios da medicina

[moderna e constitui um importante problema de saúde pública global (“World](https://paperpile.com/c/E1gbUN/bKO8)

[Health Organization (WHO)” 2005). Esta condição não se refere a uma única doença,](https://paperpile.com/c/E1gbUN/bKO8)

mas sim a um conjunto de mais de 200 diferentes patologias que compartilham

[certas características fundamentais (Tomczak, Czerwińska, and Wiznerowicz 2015).](https://paperpile.com/c/E1gbUN/fVbh)

De um ponto de vista amplo, o câncer não afeta apenas o indivíduo diagnosticado,

mas tem um impacto significativo sobre famílias, sistemas de saúde e a sociedade

como um todo. Os custos associados ao tratamento do câncer são substanciais, tanto

em termos financeiros quanto em recursos humanos e tecnológicos. A luta contra o

câncer representa um dos maiores esforços colaborativos da ciência moderna,

unindo pesquisadores, profissionais de saúde e pacientes em busca de melhores

formas de prevenção, diagnóstico e tratamento desta doença tão complexa. Avanços

contínuos na pesquisa científica, especialmente nas áreas de genômica e

imunologia, têm proporcionado uma compreensão cada vez mais profunda da

doença, levando ao desenvolvimento de tratamentos mais eficazes e personalizados

[(Tsimberidou et al. 2020).](https://paperpile.com/c/E1gbUN/uY8p)

De um ponto de vista molecular, o câncer pode ser definido como um grupo

de doenças caracterizadas pelo crescimento celular anormal e descontrolado,

[causado primariamente por mutações genéticas e variações epigenéticas (Douglas](https://paperpile.com/c/E1gbUN/uTEg)

[Hanahan and Weinberg 2011). Mutações em genes chaves para a carcinogênese, as](https://paperpile.com/c/E1gbUN/uTEg)

chamadas, em Inglês, de _driver mutations_, levam à ativação de oncogenes ou

inativação de genes supressores tumorais. Em um microambiente tumoral instável, a

aquisição sucessiva de alterações no DNA conferem à célula uma vantagem seletiva

[e um crescimento preferencial de seus clones (Shendure and Akey 2015), (Sinkala](https://paperpile.com/c/E1gbUN/OaX8)

[2023).](https://paperpile.com/c/E1gbUN/5ECw)

Apesar da existência de inúmeros tipos de câncer, sabe-se que boa parte das

células que chegam ao estado de crescimento neoplásico, se não todas, adquirem

capacidades funcionais que permitem sua sobrevivência e replicação, permitindo

assim seu eventual desenvolvimento em tumores malignos. Visando sumarizar estas

11

--- end of page=11 ---
## Página 13

capacidades funcionais fundamentais à tumorigênese, Weinberg e Hanahan, dois

pioneiros em pesquisa com câncer, publicaram pela primeira vez, em 2000, os

[hallmarks do câncer (D. Hanahan and Weinberg 2000). Desde então, com a evolução](https://paperpile.com/c/E1gbUN/y8sE)

dos estudos nesta área, a lista de capacidades funcionais vêm sendo atualizada e

expandida.

De maneira geral, células cancerígenas alcançam crescimento independente

através da geração de seus próprios sinais de crescimento, além de se adaptarem e

se tornarem insensíveis a sinais e vias supressoras de crescimento, assim como a

sinais de cascata apoptótica. Suas adaptações também permitem a manutenção dos

telômeros e assim replicação imortal, permitindo o crescimento macroscópico da

lesão que, por sua vez, supre sua necessidade aumentada de oxigênio e nutrientes

através de uma contínua angiogênese. Por fim, células cancerígenas adquirem a

[capacidade de invadir outros tecidos e gerarem metástase. Em 2011 (Douglas](https://paperpile.com/c/E1gbUN/uTEg)

[Hanahan and Weinberg 2011), a lista de hallmarks foi estendida diante da](https://paperpile.com/c/E1gbUN/uTEg)

compreensão que células malignas possuem, mesmo em condições aeróbicas, a

capacidade de obter energia através de glicólise, além de serem capaz de evadirem

detecção pelo sistema imune.

​ Segundo a Organização Mundial da Saúde, os cânceres de pulmão, mama,

cólon, reto e próstata são os cânceres mais comuns no mundo, sendo o câncer de

pulmão, em 2020, a principal causa de mortes relacionadas a câncer no mundo

[(“World Health Organization (WHO)” 2005). Por exemplo, a grande prevalência do](https://paperpile.com/c/E1gbUN/bKO8)

câncer de pulmão está fortemente relacionada ao hábito de fumo dos afetados, já

[que o tabaco possui em sua composição mais de 70 agentes mutagênicos (Jethwa](https://paperpile.com/c/E1gbUN/k2VL)

[and Khariwala 2017), fazendo com que fumantes tenham uma predisposição 10 vezes](https://paperpile.com/c/E1gbUN/k2VL)

[maior de desenvolverem câncer de pulmão do que não fumantes (Govindan et al.](https://paperpile.com/c/E1gbUN/eMTB)

[2012). Assim como o câncer de pulmão, o câncer de mama, o mais comum em](https://paperpile.com/c/E1gbUN/eMTB)

mulheres, possui sua incidência mais comumente relacionada a fatores ambientais e

estilo de vida, como alto consumo de álcool ou uma dieta com grande teor de

[gordura (Sun et al. 2017). Por outro lado, estima-se que aproximadamente 12% dos](https://paperpile.com/c/E1gbUN/2bmY)

casos de câncer de mama são genéticos, sendo estes majoritariamente relacionados

a mutações dominantes dos genes BRCA1 e BRCA2, genes envolvidos na reparação

[homóloga de quebras duplas no DNA (Paluch-Shimon et al. 2016).](https://paperpile.com/c/E1gbUN/gs4j)

12

--- end of page=12 ---
## Página 14

**1.2 Variações Pontuais (SNVs) e sua Relevância no Câncer**

As Variações de um ou poucos nucleotídeo (de 1 à 50nt), definidos como SNVs

(do inglês _Single Nucleotide Variants_ ) ou indels (do inglês _insertion or deletions_ )

representam uma das formas mais comuns de variação genética estudadas no

câncer. Os achados destes estudos têm se mostrado crucial para nossa compreensão

[da carcinogênese e o desenvolvimento de terapias oncológicas (Chakravarty and](https://paperpile.com/c/E1gbUN/uFTf)

[Solit 2021). Por exemplo, atualmente conhecemos SNVs e Indels que conferem](https://paperpile.com/c/E1gbUN/uFTf)

vantagem seletiva às células tumorais, promovendo sua proliferação e sobrevivência

[(Martínez-Jiménez et al. 2020). Existem exemplos de SNVs](https://paperpile.com/c/E1gbUN/8k8h) que afetam o

processamento do RNA mensageiro, podendo resultar em proteínas alteradas ou

[não funcionais (Marcelino Meliso et al. 2017). Há também relatos de SNVs em regiões](https://paperpile.com/c/E1gbUN/QVpz)

regulatórias podem afetar a expressão gênica, alterando o funcionamento normal da

[célula (Kosti et al. 2023). Há também estudos que demonstraram que certos tipos de](https://paperpile.com/c/E1gbUN/tq4H)

câncer apresentam padrões característicos de SNVs, conhecidos como "assinaturas

mutacionais". Estas assinaturas podem fornecer informações valiosas sobre a

etiologia do tumor e os processos mutacionais envolvidos em seu desenvolvimento

[(Barreiro et al. 2022). Por outro lado, a identificação e caracterização de algumas SNVs](https://paperpile.com/c/E1gbUN/RfYR)

e indels tem importantes implicações clínicas. Por exemplo, o perfil de SNVs pode

guiar a seleção de terapias direcionadas, melhorando a eficácia do tratamento

[(Brady, Gout, and Zhang 2022). Já, o monitoramento de SNVs específicas no DNA](https://paperpile.com/c/E1gbUN/pfIO)

tumoral circulante tem se mostrado uma ferramenta promissora para o diagnóstico

[precoce e acompanhamento da resposta ao tratamento (Connal et al. 2023). Apesar](https://paperpile.com/c/E1gbUN/4LE4)

dos avanços significativos em relação ao conhecimento sobre as variações

germinativas e somáticas presentes nos tumores, ainda existem inúmeros pontos

desconhecidos sobre a genômica tumoral, e hoje sabemos que estudar apenas as

SNVs e indels não é suficiente para entendermos o perfil mutacional existente nos

tumores. Outros tipo de variações, ainda mais complexas, precisam ser estudadas de

forma sistemática nos tumores.

13

--- end of page=13 ---
## Página 15

**1.3 Estudando variações estruturais em tumores malignos.**

No câncer, variações estruturais - mutações que abrangem comprimentos de

milhares de bases até cromossomos inteiros - também são importantes fontes de

mutações, inclusive afetando genes _drivers_ [para a doença (Quigley et al. 2018).](https://paperpile.com/c/E1gbUN/dfJd)

Diferentemente de mutações pontuais que são frequentes, mas afetam poucas

bases, as variações estruturais são mais raras, mas envolvem muito mais

nucleotídeos. As variações estruturais podem ser classificadas em deleções,

inserções, inversões, duplicações em tandem, translocações e rearranjos complexos

de extensos segmentos genômicos, cuja origem está relacionada, majoritariamente,

a erros de replicação ou reparo de fita, assim como à eventos de retrotransposição

[somática (Y. Li et al. 2020; Yang et al. 2013; Rodriguez-Martin et al. 2020).](https://paperpile.com/c/E1gbUN/aE5j+xlrv+vzQPB)

Tecnologias modernas de sequenciamento (do Inglês Next Generation

Sequencing, NGS) e análise oferecem atualmente um momento único de

caracterização destas variações e compreensão de suas consequências para a

progressão tumoral . A partir de algoritmos de bioinformática aplicados à

sequenciamentos NGS, pode-se identificar e caracterizar, de forma abrangente, a

[presença de tais mutações relacionadas à tumorigênese (Y. Li et al. 2020; Keefer et al.](https://paperpile.com/c/E1gbUN/aE5j+kYHh)

[2022). Diante dessas novas tecnologias, está sendo possível identificar variações](https://paperpile.com/c/E1gbUN/aE5j+kYHh)

complexas antes não conhecidas, como de aquelas definidas pelo evento de

chromothripsis, um evento cataclísmico que resulta em rearranjos de DNA

agrupados, com perdas, ganhos e trocas generalizadas de fragmentos de

[sequência(Cortés-Ciriano et al. 2020; Korbel and Campbell 2013)](https://paperpile.com/c/E1gbUN/ELw7+dgh9) .

**1.4 A revolução da genômica e do sequenciamento de segunda geração.**

​ Neste contexto de compreensão das diferentes estruturas e mutações do

DNA, além de suas consequências para o meio celular e seu fenótipo, o

desenvolvimento de novas formas de sequenciamento de genomas se apresenta

como um marco importante na oncologia. De um ponto de vista mais amplo, um

evento primordial que define o início da era da genômica foi a publicação “do

genoma humano”. Esse feito foi realizado pelo projeto cientifico denominado de

“Projeto Genoma Humano (HGP)”, primeiramente em 2001 (verão “rascunho”;

14

--- end of page=14 ---
## Página 16

[(Lander et al. 2001)) depois com uma versão final publicada em 2003 (International](https://paperpile.com/c/E1gbUN/w8BE)

[Human Genome Sequencing Consortium 2004). Tal projeto, coordenado pelo](https://paperpile.com/c/E1gbUN/jVoz)

Instituto Nacional de Saúde (NIH) e o Departamento de Energia (DOE), ambos dos

[Estados Unidos, envolveu um consórcio de mais de 20 laboratórios ((“Human](https://paperpile.com/c/E1gbUN/C4Wj+oX1b)

[Genome Project Timeline” 2019; The 2023).](https://paperpile.com/c/E1gbUN/C4Wj+oX1b)

​ Iniciado oficialmente em 1990, o HGP alcançou um de seus primeiros objetivos

em 1995: a liberação de um mapa físico do genoma humano. Em 1996, foi instituído

que todos os dados gerados no projeto deveriam ser disponibilizados publicamente

logo após sua criação. Em 1999, o cromossomo 22 se tornou o primeiro cromossomo

a ser inteiramente sequenciado e, em 2001, um rascunho do primeiro

sequenciamento do genoma humano foi liberado, apresentando resultados mais

rápidos do que o estabelecido pelo plano inicial do Projeto.

​ Além de alavancar a busca por formas mais rápidas e baratas de

sequenciamento genômico, o projeto HGP também esclareceu importantes pontos

para a genética moderna. Anteriormente ao projeto, acreditava-se que o DNA

humano possui elevada densidade de genes codificadores (~100 mil), sendo o

restante do DNA não funcional, também chamado de DNA lixo (ou trala, do inglês

_junk DNA_ ). Entretanto, com as descobertas do HGP, pode-se compreender melhor a

arquitetura e função do genoma. Foi identificado que a densidade de genes

codificadores é bem menor do que o esperado (~19 mil), sendo os genes não

codificadores também funcionais, envolvidos em processos como a replicação do

DNA e o splicing alternativo. Além disso, foram identificados RNAs não mensageiros,

com funções de sinalização e regulação gênica, além de uma melhor compreensão

de duplicações gênicas, inserções de elementos transponíveis e conservação

evolutiva de genes.

​ O sequenciamento de Sanger, principal método de sequenciamento da

época, foi desenvolvido em 1977 e foi utilizado de forma majoritária no HGP. Este

método se baseia na utilização de nucleotídeos radioativos ou fluorescentes que não

possuem a terminação 3-OH’ (ddNTPs). A partir de fragmentos de DNA amplificados

com esses ddNTPs, era possível a detecção da sequência de nucleotídeos em géis de

sequenciamento ou máquinas de leitura automatizadas. Este método passou por

diversas melhorias e automatizações, inclusive durante o HGP visando sua melhoria

15

--- end of page=15 ---
## Página 17

de performance, e até hoje uma versão deste método, com a leitura por eletroforese

[capilar, é muito utilizado no sequenciamento de pequenos segmentos (Slatko,](https://paperpile.com/c/E1gbUN/uSa2)

[Gardner, and Ausubel 2018).](https://paperpile.com/c/E1gbUN/uSa2)

​ Com uma crescente necessidade de criação de formas mais rápidas e baratas

de sequenciamento, os sequenciadores de segunda geração, ou sequenciamento

paralelo em larga escala, à época chamados de nova geração, passaram a ser

desenvolvidos na década de 90 e comercializados nos anos 2000. Sua principal

diferença com relação ao sequenciamento Sanger está no acoplamento da etapa

enzimática à etapa de coleta de dados, gerando dados de sequenciamento de forma

massiva e paralela.​ A maioria das tecnologias de nova geração possuem como base

- sequenciamento por síntese, uma evolução do sequenciamento Sanger. Neste, as

reações de sequenciamento acontecem em um suporte sólido contendo micro

canais ou poços, utilizando fragmentos menores de DNA e em quantidades muito

[maiores, permitindo diversos sequenciamentos de forma paralela (McCombie,](https://paperpile.com/c/E1gbUN/4mo7)

[McPherson, and Mardis 2019).](https://paperpile.com/c/E1gbUN/4mo7)

​ Um dos primeiros métodos de sequenciamento de nova geração a chegar aos

mercados foi o de pirosequenciamento 454, comercializado pela Roche e hoje em

dia já descontinuado. Neste sequenciador, fragmentos de 400-700 pb eram fixados

em _beads_ através de adaptadores. O sequenciamento ocorria em micro poços onde

eram adicionados, um por vez, reagentes contendo cada nucleotídeo. No evento da

adição do nucleotídeo correto, a reação de síntese libera um pirofosfato que era

prontamente identificado pela maquinaria. A tecnologia Ion Torrent, comercializada

pela Life Techologies, parte da Thermo Fisher, possui um princípio parecido, porém a

máquina no caso recorda a mudança de pH da solução, o que ocorre diante da

liberação de um hidrogênio com a adição de uma base correta durante a síntese.

​ Outra tecnologia de grande relevância que surgiu nesta época é o

sequenciamento Illumina, primeiramente desenvolvido pela Solexa e Lynx

Therapeutics. Neste método, fragmentos de ~500 pb são fixados em um suporte por

adaptadores em ambos lados. Repetidas reações de amplificação, cujo _primer_ é

complementar aos adaptadores, permite uma amplificação em “ponte”, criando

clusters de fragmentos iguais. Nucleotídeos fluorescentes são utilizados na síntese,

permitindo a identificação da sequência amplificada.

16

--- end of page=16 ---
## Página 18

​ Todas essas metodologias avançaram muito desde seu lançamento e podem

ser adaptadas de acordo com o uso. O que antes levou 10 anos para ser cumprido,

atualmente o sequenciamento de um genoma humano pode levar cerca de apenas

um dia. Protocolos especializados para sequenciamento de exoma, de RNA,

cromatina e metiloma são apenas alguns dos exemplos, sendo a variedade de

aplicações destes métodos ainda hoje expandida.

**1.5 Elementos Móveis: descoberta, classificação e funcionalidade.**

Durante a evolução dos eucariotos, eventos de duplicação gênica foram

importantes fatores para a origem de novos genes e evolução de genomas, sendo a

duplicação de segmentos cromossômicos a forma mais amplamente aceita e

estudada de geração de novos genes [(Ohno](https://paperpile.com/c/E1gbUN/R2gR) 1970). Entretanto, com
sequenciamento em larga escada do DNA, hoje sabe-se que os elementos

repetitivos, derivados da transposição de elementos móveis, compõe até 2⁄3 do

[genoma humano (de Koning et al. 2011) e possuíram importante papel na geração de](https://paperpile.com/c/E1gbUN/758Fq)

[novos genes e regulação gênica (Oliver and Greene 2009).](https://paperpile.com/c/E1gbUN/tD4v)

Os elementos transponíveis foram primeiro observados por Barbara McClintok

na década de 50, durante seus estudos quanto à hereditariedade de características

[do milho (McCLINTOCK 1950). McClintock identificou a existência de “genes](https://paperpile.com/c/E1gbUN/hdbt)

saltadores”, que poderiam mudar sua posição no cromossomo, além de supor que

[sua presença perto de um gene poderia afetar a ação deste gene (McCLINTOCK](https://paperpile.com/c/E1gbUN/hdbt)

[1950). Em linha com tais suposições,](https://paperpile.com/c/E1gbUN/hdbt) hoje sabe-se que os elementos transponíveis

são sequências capazes de mudar sua posição ou de se duplicarem dentro do

genoma, sendo estes presentes em praticamente todos organismos eucariotos

[(Wells and Feschotte 2020) com abundância variável entre espécies. Nos eucariotos,](https://paperpile.com/c/E1gbUN/PiTKP)

os elementos transponíveis podem ser classificados em duas classes, de acordo com

a molécula intermediária em seu processo de replicação.

Elementos transponíveis de Classe I, ou retrotransposons, são aqueles que se

replicam através da retrotranscrição de seu mRNA em uma região genômica

diferente da parental, processo comumente referenciado como “copia-e-cola”. Já os

elementos transponíveis de Classe II, ou DNA transposon (originalmente descobertos

pela Dra. McClintock), são aqueles que se mobilizam através de um processo de

17

--- end of page=17 ---
## Página 19

“recorta e cola”, em que ocorre a excisão do elemento e a realocação desse DNA em

[outra região genômica (Anisimova 2019).](https://paperpile.com/c/E1gbUN/8TLN5)

Devido ao mecanismo de copia-e-cola dos elementos transponíveis de classe

I, esta classe é a maior contribuidora para a grande extensão de DNA repetitivo na

maior parte dos genomas, compondo, por exemplo, aproximadamente 44% do

[genoma humano (“Human [ Homo Sapiens ] Genomic Dataset,” n.d.). Os](https://paperpile.com/c/E1gbUN/jhg6c)

retrotransposons, por sua vez, podem ser classificados com base na presença ou

ausência de repetições longas terminais ( _Long Terminal Repeats_ - LTRs). Aqueles

que possuem LTRs, como os retrovírus endógenos ( _Endogenous Retroviruses_
ERVs), são denominados retrotransposons da classe LTR. Já os que não apresentam

essas sequências são chamados de retrotransposons não LTR, um grupo que inclui

os elementos LINEs ( _Long Interspersed Nuclear Elements_ ) e SINEs ( _Short_

_Interspersed Nuclear Elements_ ).

​ A subclasse de retrotransposons não LTR dos LINEs é a única subclasse que,

em humanos, possui a capacidade de codificar sua própria maquinaria de replicação,

classificando-os como elementos autônomos para retrotransposição (Figura 1). Já

elementos não autônomos, como SINEs e SVAs, dependem da atuação em trans

desta maquinaria de retrotranscrição, na qual o complexo enzimático captura o RNA

transcrito destes elementos e utiliza-os como molde para a retrotranscrição,

permitindo assim suas replicações ao longo do genoma.

18

--- end of page=18 ---
## Página 20

**Figura 1: O modelo de retrotransposição de L1.** Modelo apresentando a atuação em cis do elemento L1,
com a transcrição do mRNA de L1 em sua maquinaria de retrotranscrição (A-C), seguido por
reintrodução desta maquinaria no núcleo (E), captura de um mRNA de L1 (F) e, por fim, sua
reintrodução a partir de retrotrascrição no genoma (G). Fonte: Viollet S, Monot C, Cristofari G. L1
retrotransposition: The snap-velcro model and its consequences. Mob Genet Elements. 2014 Jan
1;4(1):e28907. doi: 10.4161/mge.28907. Epub 2014 Apr 23. PMID: 24818067; PMCID: PMC4014453.

O complexo responsável pela retrotranscrição desses elementos é composto

por duas proteínas codificadas a partir das ORF1p e a ORF2p do LINE1. A proteína

traduzida da ORF1p possui o domínio de ligação à mRNA, enquanto a proteína

traduzida da ORF2p possui ação de retrotranscrição e endonuclease. O processo

conhecido como _target primed reverse transcription_ (TPRT) ocorre quandonovas

inserções se iniciam pelo corte da ORF2p em uma fita de DNA, liberando uma

extremidade 3’-OH que é utilizada como _primer_ para a transcrição reversa da

moléculas de RNA molde ( _in cis_, para o mRNA do LINE1; _in trans_ para outros RNAs),

formando assim um híbrido RNA:DNA intermediário e posterior integração

genomicas e criação da nova cópia.

**1.6 Retrocópias de mRNAs ou pseudogenes processados: descoberta e**

**características gerais.**

Em humano, esta maquinaria enzimática endógena, produzida mais

[especificamente pelos LINE1-Hs (Bourque et al. 2018), atua preferencialmente](https://paperpile.com/c/E1gbUN/t1vFC) _in cis_,

19

--- end of page=19 ---
## Página 21

realizando a retrotranscrição de seu próprio mRNA e ainda é ativa em certos

[contextos ao longo do desenvolvimento embrionário (Muotri et al. 2005) e em](https://paperpile.com/c/E1gbUN/kG3d)

[doença (Burns 2017). Hoje esse processo ajuda a aumentar as mais de 500 mil cópias](https://paperpile.com/c/E1gbUN/Fpqr)

de L1 presentes no genoma humano. Vale ressaltar que estima-se que uma pessoa

[possui apenas 100 cópias fixadas potencialmente ativas (Brouha et al. 2003) e por](https://paperpile.com/c/E1gbUN/ShndP)

[volta de 100 polimórficas (Naslavsky et al. 2022).](https://paperpile.com/c/E1gbUN/hhL1)

Já a atuação da maquinaria de L1 _in trans_, ou seja, a captura e

retrotransposição de outros mRNAs que não os do L1 e outros SINEs, como mRNA de

um gene codificador, criando uma nova cópia deste gene, conhecida como

[retrocópia (Kaessmann, Vinckenbosch, and Long 2009; Navarro and Galante 2013,](https://paperpile.com/c/E1gbUN/Yypfi+30Pnr+OzO88)

[2015).](https://paperpile.com/c/E1gbUN/Yypfi+30Pnr+OzO88)

Devido à criação de retrocópias através do uso de um mRNA processado, que,

entre outras características, passou pela excisão de íntrons e adição de cauda poli-A,

as retrocópias possuem características intrínsecas que facilitam sua identificação

[através de ferramentas de bioinformática (Miller et al. 2020; Conceição et al. 2024;](https://paperpile.com/c/E1gbUN/k0Roi+JnRG+PYNbh)

[Bim et al. 2019). Em resumo espera-se que uma retrocópia presente no genoma](https://paperpile.com/c/E1gbUN/k0Roi+JnRG+PYNbh)

possua: 1. um gene parental (cópia gênica) do qual a retrocópia teve origem e tem

múltiplos éxons; 2. ausência de sequências intrônicas (presentes no gene parental) e

uma única região exônica contígua; 3. presença da cauda poli A na região genômica;

4. repetições diretas de aproximadamente 8 a 12 nucleotídeos flanqueando-a

[retrocópia (Vanin 1985) (Figura 2).](https://paperpile.com/c/E1gbUN/vh7kh)

20

--- end of page=20 ---
## Página 22

**Figura 2: Fluxo da informação na retrotransposição de mRNAs.** Representação de uma retrocópia
gerada a partir de um gene parental, localizado no cromossomo 1, do qual o mRNA processado é
introduzido por retrotranscrição no cromossomo 2, gerando uma retrocópia com alta similariedade à
seu gene parental, ausência de sequências intrônicas, presença de cauda poli A e repetições diretas
flanqueando-a Fonte: Thiago L A Miller, Fernanda Orpinelli Rego, José Leonel L Buzzo, Pedro A F
Galante, sideRETRO: a pipeline for identifying somatic and polymorphic insertions of processed
pseudogenes or retrocopies, Bioinformatics, Volume 37, Issue 3, 1 February 2021, Pages 419–421,

No caso das retrocópias fixadas e, naturalmente, mais antigas (conservadas

entre humanos e roedores, por exemplo) algumas dessas características (e.g.,

evidência da cauda poli-A e contiguidade da região exônica, a qual pode apresentar

inserções de TEs) podem não ser evidentes, porém os algoritmos computacionais

[ainda assim conseguem detectar tais eventos (Navarro and Galante 2013; Miller et al.](https://paperpile.com/c/E1gbUN/30Pnr+k0Roi+k1mUA)

[2020; Schrider et al. 2013).](https://paperpile.com/c/E1gbUN/30Pnr+k0Roi+k1mUA)

**1.7 Retrocópias fixadas.**

Atualmente sabemos que existem aproximadamente 8.000 retrocópias

[fixadas no genoma humano (Navarro and Galante 2015; Conceição et al. 2024). Tais](https://paperpile.com/c/E1gbUN/OzO88+JnRG)

duplicatas gênicas são derivadas, sobretudo, de genes com alto nível transcricional

[em células germinativas (Beck et al. 2011). Entretanto, as retrocópias são comumente](https://paperpile.com/c/E1gbUN/VW3mz)

descartadas em análises envolvendo expressão gênica. A principal razão deste

descarte tem a suas origem nos primeiros estudos de retrocópias. Na década de

[1980, quando as retrocópias começaram a ser identificadas (Takahashi et al. 1982; Hall](https://paperpile.com/c/E1gbUN/54nfC+pfiUw)

[et al. 1983), alguns pesquisadores passaram a chamá-las de pseudogenes](https://paperpile.com/c/E1gbUN/54nfC+pfiUw)

processados e "mortas a chegada" na integração genômica (para uma revisão

21

--- end of page=21 ---
## Página 23

[(Kaessmann, Vinckenbosch, and Long 2009)). Isso ocorreu sobretudo porque, devido](https://paperpile.com/c/E1gbUN/Yypfi)

a ausência de sequências reguladoras para a transcrição (regiões promotoras), em

teoria, essas cópias gênicas não poderiam ser transcritas e, consequentemente,

segundo tais autores, não seriam funcionais. Entretanto, estudos nos últimos 20 anos

[mostram o contrário (para uma revisão (Staszak and Makałowska 2021; Kaessmann,](https://paperpile.com/c/E1gbUN/lWsKf+Yypfi+ZJJ1Q)

[Vinckenbosch, and Long 2009; Casola and Betrán 2017)) e já há diversos exemplos de](https://paperpile.com/c/E1gbUN/lWsKf+Yypfi+ZJJ1Q)

[retrocópias funcionais (Poliseno et al. 2010; Karreth et al. 2015; Shashidharan and](https://paperpile.com/c/E1gbUN/dRTXt+otvdw+XIm3V)

[Plaitakis 2014).](https://paperpile.com/c/E1gbUN/dRTXt+otvdw+XIm3V)

Diversos retrogenes (retrocópias fixadas e funcionais) e suas funções já foram

[estudados e caracterizados (Kaessmann, Vinckenbosch, and Long 2009; Carelli et al.](https://paperpile.com/c/E1gbUN/Yypfi+3ir1Y+OzO88)

[2016; Navarro and Galante 2015). Um exemplo bem conhecido é a retrocópia GLUD2,](https://paperpile.com/c/E1gbUN/Yypfi+3ir1Y+OzO88)

codificadora de uma isoforma da proteína glutamato desidrogenase (GDH) de

importante papel em processos cognitivos. Após um processo evolutivo de acúmulo

de mutações randômicas e seleção positiva, o gene GLUD2 passou a produzir uma

proteína GDH que se diferencia da isoforma produzida pelo gene parental GLUD1

devido à sua funcionalidade em contextos fisiológicos diferentes, especialmente em

tecidos neurais, conferindo assim (uma possível) vantagem evolutiva aos primatas

[durante o período de desenvolvimento cerebral (Shashidharan and Plaitakis 2014).](https://paperpile.com/c/E1gbUN/XIm3V)

Outros exemplos marcantes são as retrocópias PTENP1 (do gene PTEN)

[(Poliseno et al. 2010); e a BRAFP1 (do gene BRAFP1) (Karreth et al. 2015); cujos](https://paperpile.com/c/E1gbUN/dRTXt)

transcritos agem como sequestradores endógenos de microRNAs (do Inglês,

competing endogenous RNA) e regulam a atividade de seus genes parentais

[(Salmena et al. 2011). Apesar do PTENP1 e do BRAFP1 possuírem um mecanismo](https://paperpile.com/c/E1gbUN/DJoZy)

análogo de atuação (como ceRNAs), este processo confere à retrocópia PTENP1

atividade supressora de tumor (pois esta sequestra miRNAs que reprimem a

expressão do gene supressor tumoral PTEN). Por outro lado, a retrocópia BRAFP1

atua como proto-oncogênica (sequestrando miRNAs que fariam a repressão do

proto-oncogene BRAF), porém essa retrocópia não aparece transcrita em condições

fisiológicas normais, podendo ser transcritas em tumores. Estes dois exemplos

evidenciam as distintas consequências transcricionais e o complexo processo de

regulação da expressão gênica que a retrotranscrição das retrocópias pode

22

--- end of page=22 ---
## Página 24

ocasionar. Outros estudos sugerem diversas outras funcionalidades e mecanismo de

[atuação para as retrocópias (para uma revisão, ver (Casola and Betrán 2017).](https://paperpile.com/c/E1gbUN/ZJJ1Q)

**1.8 Retrocópias polimórficas e somáticas**

Além dessas retrocópias supracitadas, as quais são fixadas no genoma

humano, também temos aquelas não fixadas (chamadas de retroCNVs), isto é,

[retrocópias polimórficas na população humana (Ewing et al. 2013; Schrider et al. 2013;](https://paperpile.com/c/E1gbUN/Rd1HI+k1mUA+luepZ)

[Abyzov et al. 2013)) ou mesmo de origem somática em algumas condições](https://paperpile.com/c/E1gbUN/Rd1HI+k1mUA+luepZ)

[patológicas (Cooke et al. 2014). Ainda sabemos pouco sobre tais retroCNVs, porém](https://paperpile.com/c/E1gbUN/x8wVH)

pelo fato delas causarem variações genômicas envolvendo centenas ou milhares de

nucleotídeos, busca-se, sobretudo, mais informações sobre o papel de tais eventos,

por exemplo, na origem e desenvolvimento de doenças, tal como - câncer

[(Rodriguez-Martin et al. 2020).](https://paperpile.com/c/E1gbUN/vzQPB)

[Em 2019, Bim et al (Bim et al. 2019), em uma colaboração com o nosso grupo,](https://paperpile.com/c/E1gbUN/PYNbh)

constatou a presença de uma retrocópia somática do oncogene RET em amostras de

carcinoma medular de tireoide (MTC). Tal inserção constituiria um desequilíbrio

alélico em portadores de RET mutante, levando ao desenvolvimento da forma

hereditária de MTC e demonstrando o potencial de retroCNVs em contribuir para a

[gênese de tumores. Já outro estudo descritivo de 2014 (Cooke et al. 2014) constatou,](https://paperpile.com/c/E1gbUN/x8wVH)

entre 660 amostras de câncer, a presença de 42 eventos de inserção de retroCNVs

em 17 amostras de câncer de pulmão e câncer colorretal. Os autores relatam

diferentes consequências transcricionais, desde a expressão de inserções intrônicas

até inativação de inserções exônicas, e enfatizam o papel dos retroCNVs somáticos

no desenvolvimento do câncer e potencial de alteração de atividades transcricionais.

Portanto, esses dois estudos pontuais sugerem que pode haver uma contribuição

das retroCNVs no processo de origem, manutenção e eventual progressão tumoral.

Entretanto, vale ressaltar que tais papéis funcionais ainda não foram

sistematicamente explorados ou elucidados.

23

--- end of page=23 ---
## Página 25

**1.9** **O** **desenvolvimento** **e** **a** **evolução** **da** **Bioinformática** **e** **algoritmos**

**computacionais.**

Com o desenvolvimento de tecnologias de sequenciamento e crescente

interesse da compreensão do DNA humano e suas variações, também se cria a

necessidade de técnicas de análise e montagem das moléculas sequenciadas. Um

dos primeiros programas de montagem de sequências, o COMPROTEIN, foi

desenvolvido entre 1958 e 1962 a partir dos esforços conjuntos de Margaret Dayhoff e

Robert S. Ledley. Dayhoff, por muitos considerada a mãe da bioinformática, era uma

estudante de doutorado que via o potencial de métodos de computação nas áreas

[de biologia e medicina (Gauthier et al. 2019).](https://paperpile.com/c/E1gbUN/wZ4i)

Na década de 50 acreditava-se amplamente que as proteínas eram a principal

molécula responsável pela informação genética; deste modo, até esta época, os

esforços de sequenciamento eram focados na identificação das sequências de

aminoácidos de proteínas. O algoritmo COMPROTEIN foi justamente desenvolvido

para auxiliar na montagem de sequências primárias de proteínas através do

alinhamento de sequências de peptídeos contínuos gerados por sequenciamento

[Edman de polipeptídeos fragmentados (Dayhoff and Ledley 1962) .](https://paperpile.com/c/E1gbUN/3UfT)

Já na década de 1970, com a identificação dos 64 códons responsáveis pela

síntese de proteínas e a popularização do postulado de Francis Crick, atualmente

conhecido como o Dogma Central da Biologia, que reflete as descobertas da época

na medida que coloca o DNA como a molécula base da informação genética, da qual

todas as outras moléculas, como o RNA e proteínas, são produzidos, colocaram o

DNA como novo foco do sequenciamento.

No início da fase de sequenciamento do DNA, sequenciadores como os que

empregavam a tecnologia Sanger eram capazes de sequenciar pequenos

fragmentos de DNA. Deste modo, os primeiros algoritmos de sequenciamento

exerciam tarefas mais básicas como identificação de sobreposições entre sequências

do gel, a fim de montar a sequência inicial analisada e anotar e manipular os

arquivos de sequências

​ Já com o desenvolvimento de metodologias capazes de produzir milhares de

longas sequências, sequenciando até genomas completos, viu-se na comparação

das leituras com um genoma de referência uma forma mais eficaz e automatizada

24

--- end of page=24 ---
## Página 26

de montagem da sequência alvo, ao invés de uma montagem de novo. Visando

suprir essa necessidade, juntamente ao desenvolvimento do sequenciamento de

segunda geração, também houve um grande desenvolvimento de algoritmos de

alinhamento de leitura baseados em diferentes estratégias de comparação de

sequências.

Neste contexto, o Projeto Genoma Humano, por sua vez, não só impulsionou o

desenvolvimento de tecnologias de montagem de novo, como permitiu o

desenvolvimento do primeiro genoma de referência humano, além de disponibilizar

publicamente os dados necessários para a análise e compreensão do genoma

humano, permitindo a descoberta de novos genes, identificação da estrutura

primária de proteínas de forma massiva, estudo da variação entre indivíduos e suas

mutações, além de diversos outros achados para auxílio na medicina.

​ Além dos algoritmos de alinhamento, também se fez necessário o

desenvolvimento de algoritmos capazes de interpretar esses dados, seja em busca

de padrões genéticos, identificação de genes e os diferentes tipos de mutações em

comparação com a referência, identificação de variantes de mRNA e suas

quantificações, predição de ORFs, assim como comparação entre espécies para

determinação de graus de homologia.

Alguns tipos de mutações e alterações genéticas, como inserções e

duplicações, apresentam uma maior dificuldade de identificação devido à diferença

do alvo em relação ao genoma de referência, questões essas que impulsionando a

melhoria do sequenciamento e dos algoritmos desenvolvidos, visando diminuir essas

taxas de erro e prover saídas para a identificação de sequências complexas de serem

sequenciadas e alinhadas.

Faz-se necessário a combinação da metodologia de sequenciamento ideal

para o objetivo da pesquisa, juntamente à utilização de algoritmos de alinhamento e

análise para O sequenciamento pareado, em que ocorre a leitura de um fragmento a

partir de ambas as orientações da fita, foi um dos métodos modernos que permitiu o

aumento da acurácia de leitura. Já outras tecnologias mais recentes, como o

sequenciamento da Oxford Nanopore Technologies, permitem o sequenciamento de

longas sequências de DNA gerando leituras de até milhares de pares de base, porém

introduzindo outros tipos de erros devido à exaustão da polimeras e.

25

--- end of page=25 ---
## Página 27

**1.10 Linhagens celulares**

Linhagens celulares (do Inglês, _cell lines_ ) são modelos _in vitro_ amplamente

utilizados em diferentes campos da pesquisa biomédica em oncologia, o qual se

estende da pesquisa básica à descoberta de biomarcadores e novas drogas para o

[tratamento tumoral (Gazdar, Gao, and Minna 2010). Desde o estabelecimento da](https://paperpile.com/c/E1gbUN/01BZz)

primeira linhagem celular de câncer _in vitro_ [em 1953 (Scherer, Syverton, and Gey](https://paperpile.com/c/E1gbUN/UyaYQ)

[1953), os modelos celulares vem permitindo um avanço imensurável na compreensão](https://paperpile.com/c/E1gbUN/UyaYQ)

[da fisiopatologia do câncer (Neve et al. 2006), previsão de respostas celulares](https://paperpile.com/c/E1gbUN/Nstt3)

[(Barretina et al. 2012), estabelecimento de biomarcadores (Garnett et al. 2012), e](https://paperpile.com/c/E1gbUN/kDuBU)

consequentemente no desenvolvimento de terapias antitumorais mais eficazes

[(Shoemaker 2006; Gazdar et al. 2010).](https://paperpile.com/c/E1gbUN/s5kAM+bIWxn)

Apesar de alguns questionamentos quanto à acurácia genética e uso de

modelos celulares, a era pós genômica vem ressignificando a relevância das cell lines

no estudo do câncer. Através da caracterização molecular por meio de

sequenciamento de nova geração, análise do perfil mutacional, análise da expressão

[gênica e ferramentas de edição genômica como o CRISPR-cas9 (Doench 2018), está](https://paperpile.com/c/E1gbUN/BJ6US)

sendo possível investigar (e manipular) detalhes do processo de origem e

[manutenção tumoral (Zhao et al. 2009; Adey et al. 2013; Clark et al. 2010).](https://paperpile.com/c/E1gbUN/ONzUx+okCVJ+pz52B)

**1.11 A base de dados Cancer Cell Line Encyclopedia (CCLE)**

O banco de dados Cancer Cell Line Encyclopedia (CCLE) reúne dados

genéticos de expressão gênica, número de cópias cromossômicas e de

sequenciamento, com dados farmacotécnicos de drogas antitumorais de 1.457

linhagens celulares. Através destas informações, não só é possível uma melhor

compreensão do ambiente celular de tumores e seu metabolismo, como também a

realização de identificação de variantes genéticas, predição de alvos moleculares, e o

[estudo de terapias celulares em larga escala (Barretina et al. 2012; H. Li et al. 2019). Em](https://paperpile.com/c/E1gbUN/kDuBU+60Hb5)

[busca da otimização destas informações, Ghandi e colaboradores (Ghandi et al. 2019)](https://paperpile.com/c/E1gbUN/Fkp3I)

desenvolveram análises complementares visando a caracterização de diversas

propriedades moleculares adicionais, entre elas _splicing_ de RNA, metilação de DNA e

modificação de histonas. Felizmente estes dados estão disponíveis publicamente

26

--- end of page=26 ---
## Página 28

para serem analisados por pesquisadores com perguntas pertinentes e ferramentas

computacionais adequadas.

Neste contexto, está claro que há uma grande relevância em se utilizar de

modelos celulares para se estudar diversos aspectos genéticos e epigenéticos

relacionados à origem, manutenção e progressão do câncer. É lógico, também,

imaginar que tais modelos celulares sejam relevantes para se estudar o perfil e o

possível papel funcional de inserções somáticas de retroCNVs na origem e

manutenção do câncer.

27

--- end of page=27 ---
## Página 29

## OBJETIVOS

**2.1 Objetivo geral**

Através de modelos de linhagens celulares, análises computacionais e moleculares,

identificar a ocorrência, frequência e a possível importância funcional de eventos de

retroCNVs para a origem e manutenção tumoral.

**2.2 Objetivos específicos**

2.2.1 - Investigar bancos de dados de sequenciamento e identificar linhagens

celulares com dados pareados de sequenciamento de genomas completos ( _Whole_

_Genome Sequencing_ ) e dados de expressão gênica por _RNA sequencing_ .

2.2.2 - Processar os dados de sequenciamento genômico completo de linhagens

celulares e identificar eventos polimórficos e, sobretudo, somáticos de retroCVNs

(retrocópias não fixadas).

2.2.3 - Entre os eventos somáticos de retroCNVs, identificar aqueles que possuem um

possível papel funcional ( _e.g_ ., eventos inseridos em éxons ou íntrons de genes

relacionados ao câncer, eventos em regiões promotoras de genes supressores

tumorais), por exemplo, perturbando a expressão de genes chaves para o câncer

( _cancer genes_ ).

2.2.4 - Correlacionar o perfil de eventos de retroCNVs com informações dos tumores

dos quais as linhagens foram derivadas e investigar - computacionalmente - fatores

moleculares envolvidos na origem das retroCNVs, tal como a atividade de _Long_

_Interspersed Nuclear Element 1_ (LINE-1).

2.2.5 - Confirmar, por PCR e sequenciamento Sanger, eventos somáticos de

retroCNVs em linhagens celulares, como foco em eventos que podem perturbar a

expressão gênica.

28

--- end of page=28 ---
## Página 30

## MATERIAIS E MÉTODOS

**3.1 Dados públicos**

Para a realização das análises, foram utilizados dados de 329 linhagens

tumorais do projeto Cancer Cell Line Encyclopedia (CCLE)

[(https://sites.broadinstitute.org/ccle) e com as sequencias disponibilizadas através](https://sites.broadinstitute.org/ccle)

do Sequence Read Archive (SRA), sob o número de acesso PRJNA523380. Foi

realizado o _download_ dos dados brutos de sequenciamento de genoma completo

(WGS) gerados a partir de sequenciadores Illumina HiSeq 2000, e de dados pareados

de RNA-Seq, obtidos no sequenciador Illumina HiSeq 2500.

**3.2 Alinhamento dos arquivos FASTA**

3.2.1 Dados de WGS

Após baixar os arquivos FASTq do sequenciamento de genoma completo das

329 linhagens celulares, as sequencias foram alinhados contra o genoma humano de

referência (versão GRCh38/hg38), com 25 cromossomos (chr1-22, X, Y e chrM),

[utilizando o alinhador BWA mem (10.1093/bioinformatics/btp324; parâmetro](https://doi.org/10.1093/bioinformatics/btp324) _default_ ).

3.2.2 Dados de RNA-Seq

Os dados de RNA-Seq também foram baixados no formato FASTq e

[processados utilizando o algoritmo Kallisto (10.1038/nbt.3519; parametros](https://doi.org/10.1038/nbt.3519) _default_ )

com o transcriptoma humano de referencia obtido a partir do GENCODE

[(https://www.gencodegenes.org/; versão 38). Para transformar a expressão de](https://www.gencodegenes.org/)

[transcritos para genes, utilizamos a biblioteca tximport em R (Soneson, Love, and](https://paperpile.com/c/E1gbUN/TAF5)

[Robinson 2015). Por fim, foram criados arquivos agregados por tecido, de contagem](https://paperpile.com/c/E1gbUN/TAF5)

de reads e quantificação em TPM para a expressão gênica.

**3.3 Identificação de retrocópias utilizando a ferramenta sideRETRO**

Para identificar as retroCNVs, seguimos uma estratégia bem organizada e

centrada em um algoritmo desenvolvido pelo nosso grupo (Figura 3). Em detalhes,

29

--- end of page=29 ---
## Página 31

os arquivos bam resultantes do alinhamento dos Fastq de WGS foram utilizados

como _input_ [do programa sideRETRO (Miller et al. 2020), um algoritmo desenvolvido](https://paperpile.com/c/E1gbUN/k0Roi)

pelo grupo do Dr. Galante, o qual é capaz de identificar inserções (incluíndo

somáticas) de retrocópias em dados de sequenciamento por NGS.

**Figura 3: Esquema representando a metodologia resumida do projeto.** Através de dados de

sequenciamento de genoma completo (WGS) e de transcriptomas (RNAseq) de linhagens celulares,

utilizaremos ferramentas computacionais (e.g., sideRETRO) para identificar eventos somáticos e

potencialmente funcionais de retroCNVs. Tais eventos serão investigados em detalhe e alguns serão

validados experimentalmente.

Para tanto, o sideRETRO utiliza-se de alinhamentos anormais des _reads_ .

Devido à estrutura inerente das retrocópias somáticas, na qual o mRNA processado é

inserido numa região diferente do gene parental, espera-se a existência de

alinhamentos anormais nos locais onde ocorre junção exon-exon, assim como na

junção retrocópia-sequência hospedeira (ponto de inserção).

Entre estes alinhamentos anormais, os _splitted reads_ destacam-se em

importância para a identificação de retrocópias somáticas. Esse tipo de alinhamento

30

--- end of page=30 ---
## Página 32

ocorre quando um par de _reads_ é gerado a partir da junção entre o cromossomo

hospedeiro e retrocópia, sendo um lado do par sequenciado no cromossomo

hospedeiro, enquanto o outro lado alinha-se sobre o ponto de inserção da retrocópia,

como ocorre na Figura 4.

**Figura 4: Esquema representando um par de reads gerados a partir do sequenciamento do ponto**
**de inserção de uma retrocópia.** Representação de como _splitted reads_, um padrão de alinhamento
anormal, se forma no genoma analisado. R1 representa um _read_ que se alinha próximo ao ponto de
inserção da retrocópia, cujo alinhamento será normal no genoma de referência. Já R2, seu par,
encontra-se em cima da junção gene hospedeiro/retrocópia, formando assim um _splitted read,_ padrão
no qual parte do read alinha-se no gene parental, próximo ao seu par e ao ponto de inserção, e o
restante do _read_ alinha-se no gene parental, devido à semelhanã da retrocópia com este gene. Imagem
adaptada de [https://sideRETRO.readthedocs.io/en/latest/intro.html.](https://sideretro.readthedocs.io/en/latest/intro.html)

Devido à inexistência dessa junção no genoma de referência, assim como à

homologia entre a retrocópia e seu gene parental, ao alinhar tais reads no genoma

de referência, um read irá alinhar no gene hospedeiro, enquanto o read que foi

formado no ponto de inserção terá parte de sua sequência alinhada no cromossomo

hospedeiro e parte no gene parental, sendo esta a parte suplementar do read, como

demonstrado no Figura 5.

31

--- end of page=31 ---
## Página 33

.

**Figura 5: Esquema representando um par de** _**splitted reads**_ **alinhados no genoma de referência.**
Neste padrão, o alinhador reconhece que o _read_ R1 alinha-se com o genoma de referência, em toda sua
sequência, enquanto seu par, R2, possui apenas parte de sua sequência alinhada no genoma de
referência, na área esperada (gene hospedeiro), devido à sua posição sobreposta ao ponto de inserção
da retrocópia. O restante de R2, denominado sequência suplementar, alinha-se no gene parental.
Imagem adaptada de https://sideRETRO.readthedocs.io/en/latest/intro.html.

Caso um dos pares não seja gerado pelo ponto de inserção, e sim um pouco

depois do mesmo, são gerados alinhamentos em que os pares encontram-se em

diferentes cromossomos. Outro tipo de alinhamento que também se espera de

inserções de retrocópias são alinhamentos de pares em diferentes exons do mesmo

gene, gerados a partir de pares de _reads_ resultantes da junção exon-exon da

retrocópia.

Através do sideRETRO, obtêm-se um arquivo VCF com as informações quanto

à posição genômica e em qual fita onde ocorreu a inserção, a identificação do gene

parental e o contexto genômico do gene hospedeiro (host), assim como genótipo e

haplótipo da isenção. Tais informações foram então utilizadas para uma análise

compreensiva da presença e distribuição das retrocópias somáticas entre as

linhagens celulares. Além disso, juntamente à análise dos reads anormais gerados na

inserção, foi possível o desenho dos primers utilizados na parte prática do projeto.

32

--- end of page=32 ---
## Página 34

**3.4 Análise de expressão gênica ​**

Em busca de indicativos da funcionalidade das retrocópias anteriormente

identificadas, foram utilizados os dados de RNA-Sequencing (RNA-Seq) de cada

linhagem celular (também gerado e disponibilizado pelo CCLE). Vale destacar que já

tomamos o cuidado de escolher linhagens celulares contendo o dado pareado de

sequenciamento de genoma completo e expressão gênica (RNA-Sequencing).

​ Devido à experiência do grupo com identificação da expressão de retrocópias,

a devida atenção foi dada para a quantificação de leituras ( _reads_ ) que alinhem de

forma única com a retrocópia, e não com seu gene parental. Também investigamos

se eventos de retroCNVs somáticos podem perturbar a expressão de genes próximo

a região de inserção - por isso a importância de termos o WGS e RNA-seq das

mesmas linhagens celulares. Investigamos a expressão gênica, a formação de

transcritos quiméricos e eventos aberrantes de _splicing_ alternativo em genes com

retroCNVs (somáticos) inseridos em íntrons e éxons.

**3.5 Seleção de linhagens celulares e eventos de retrotranscrição**

Para seleção das linhagens celulares e eventos de validação, primeiramente foi

analisada a sobreposição entre linhagens com WGS analisado e linhagens

pré-disponíveis no estoque do Hospital Sírio Libanês. Dentre as linhagens que

cumpriam esse requisito, foi analisado também se a linhagem apresentava um bom

histórico de cultura no laboratório de cultura celular e se todos os componentes

necessários para a sua cultura estavam em estoque.

Dentre as linhagens candidatas para validação em laboratório, foram

selecionados os eventos que estavam inseridos em regiões que permitiam o

desenho de primers (regiões não repetitivas e com boa cobertura no

sequenciamento de genoma completo).

33

--- end of page=33 ---
## Página 35

**3.6 Desenho de** _**primers**_ **para validação dos eventos somáticos de retroCNVs**

​ A partir das leituras envolvidas na identificação e definição do local do evento

de retrotranscrição (retroCNV), foram montadas as supostas sequências originais e, a

partir delas e da sequência referência, foi realizada a seleção de primers para

validação. Para desenho dos _primers_, foi utilizada a ferramenta Primer3. Os

parâmetros de comprimento (18-22 nt), temperatura de fusão (TM entre 58-62 °C),

conteúdo GC (40-60%) e comprimento do produto (100-300 pb) foram otimizados de

acordo com cada caso, evitando a formação de estruturas secundárias indesejadas

como dímeros de primers ou hairpins.

Em conjunto com o aluno Lucas Gomes e a Dra. Paula Fontes, as etapas

descritas abaixo (3.7 a 3.10) foram realizadas.

**3.7 Cultura celular**

A cultura celular das linhagens selecionadas foi realizada seguindo os

protocolos indicados pela ATCC (American Type Culture Collection) e com os

protocolos adicionais gerados pelo laboratório de cultura celular do Hospital Sírio

Libanês quando necessário. O principal meio de cultura utilizado foi o R10, composto

por RPMI (Roswell Park Memorial Institute) complementado com 10% de soro fetal

bovino.

​ Todos os procedimentos foram realizados sob condições assépticas na capela

de fluxo laminar. A manutenção das linhagens foi feita em uma incubadora com

controle de temperatura à 37°C e atmosfera com 4% de CO2. As passagens celulares

foram realizadas quando as culturas atingiam 80-90% de confluência, momento no

qual era realizado a dissociação celular utilizando tripsina e subsequentemente

distribuição em novas placas com meio fresco.

**3.8 Extração de DNA**

O DNA dos _pellets_ celulares foi extraído utilizando o kit “QIAamp DNA Blood

Mini Kit” (QIAGEN) de acordo com o protocolo do fabricante e armazenado em

geladeira (4-8°C). O DNA genômico foi quantificado utilizando o equipamento

nanodrop e sua integridade e pureza foi determinada em gel de agarose 0.8% TBE 1x.

34

--- end of page=34 ---
## Página 36

**3.9 PCR**

​ As reações em cadeia da polimerase (Polymerase Chain Reaction - PCR) foram

realizadas com o DNA genômico previamente obtido, no equipamento GeneAmp®

PCR System 9700 (Applied Biosystems) . Como controle negativo para inserções

somáticas, foi utilizado o DNA de linfócito de amostras de voluntários saudáveis e

reações sem DNA. Os produtos das reações foram analisados por eletroforese em gel

de agarose 1% TBE1X.

**3.10 Sequenciamento Sanger**

​ Os produtos de PCR foram extraídos do gel utilizando tratamento com

NucleoSAP por 30 minutos, processo que permite a desfosforilação de dNTPs e

degradação dos _primers_ . Após incubação e inativação da reação, o DNA extraído é

tratado com Big Dye e, juntamente aos _primers_, tampão e água, num tubo de 0.2

mL, o sequenciamento é realizado em um termociclador Veriti, com o programa

SeqStudio, com as seguintes etapas:

●​ 96 °C por 1 minuto,

●​ 35 ciclos de 96 °C por 15 segundos,

●​ 50 °C por 15 segundos,

●​ 60 °C por 4 minutos]

●​ 4 °C infinitamente.

Após a finalização do sequenciamento, a reação é tratada com X-Terminator

para remoção do excesso de terminadores de DNA. O produto resultante é

imediatamente levado ao sequenciador ou armazenado em temperatura ambiente

por até 48h.

O sequenciamento de Sanger foi realizado no equipamento SeqStudio

(ThermoFisher). Os eletroferogramas gerados foram analisados utilizando o software

BioEdit.

35

--- end of page=35 ---
## Página 37

## RESULTADOS E DISCUSSÃO

**4.1 Análise inicial dos WGS das 329 linhagens celulares.** ​

O ponto de partida deste projeto foi o _download_ dos dados de

sequenciamento do genoma completo (WGS) das 329 linhagens celulares.

Escolhemos tais linhagens depois de analisarmos todas àquelas presentes no CCLE

(~1000) e selecionar todas contendo dados de WGS e expressão gênica (por

RNA-seq). Na Tabela 1 temos a quantidade média de sequências ( _reads)_ e cobertura

estimada para o genoma. Para facilitar a visualização dos dados, eles foram

agrupados de acordo com o tecido primário do tumor que fora usado para se

estabelecer (derivar) cada linhagem celular. Vale notar que 8 linhagens não

apresentaram sequenciamento por reads pareado, apenas _single reads_, e por isso

foram removidos das análises posteriores deste projeto.

O processo de _download_ dos arquivos de WGS foi trabalhoso, exigiu muita

organização e levou um tempo longo. Para cada arquivo FASTq baixado, também

baixamos o arquivo MD5 do arquivo original e calculamos o MD5 da cópia recém

baixada. O MD5 é uma métrica computacional (um conjunto de 32 caracteres (hash)

único por arquivo) de verificação para checar a integridade dos dados presentes em

um arquivo copiado (baixado). Desta maneira, avaliamos individualmente todos os

_downloads_ e, quando não estavam intactos (~15% dos casos na execução inicial),

iniciamos o processo novamente dos arquivos incompletos. Em condições normais,

levamos aproximadamente 12h para fazer o _download_ dos dados de cada linhagem

(arquivos de ~40GB). Ao todo, levamos aproximadamente 160 dias (12 x 329) para

baixarmos todos os dados. Aqui vale dizer que paralelizar o _download_ não foi uma

opção, pois a taxa de _download_ diminuía proporcionalmente ao número de

paralelizações. Com o download completo pronto, iniciamos a exploração

sistemática destes dados.

36

--- end of page=36 ---
## Página 38

**Tabela 1: Dados de WGS separados por linhagens.** A tabela abaixo apresenta a quantidade de cell
lines por tipo de tecido, as quais possuem dados de WGS e RNA-Seq. O número de sequências/ _reads_ e
cobertura médio por linhagem celular (Cell line) refere-se aos dados de sequenciamento de genoma
completo. O número de leituras (reads) está em milhões (M).

Tecido _Cell lines_ _Reads_ (M) Cobertura

Pulmão 98 630 41,9x

Mama 35 626 42,2x

Ovário 23 636 42,8x

Intestino grosso 23 614 41,1x

Estômago 21 641 43,2x

Pele 19 592 39,9x

Sistema nervoso central 15 613 41,3x

Linfóide e hematopoiético 14 622 41,9x

Endométrio 11 593 40,0x

Pâncreas 11 609 41,0x

Fígado 10 634 42,0x

Esôfago 10 629 41,7x

Rim 8 570 38,4x

Tecidos moles 7 606 40,8x

Trato urinário 7 624 42,1x

Trato aerodigestivo superior 6 629 42,4x

Próstata 3 659 44,4x

Pleura 2 624 42,0x

Tireóide 2 615 41,5x

Gânglio Autonômico 2 566 38,1x

Intestino delgado 1 566 37,9x

Osso 1 677 45,6x

Primeiro investigamos a cobertura média de sequenciamento gerada para as

linhagens celulares, neste casos nomeadas de acordo com o tumor primário e sua

equivalente nomenclatura do TCGA, Figura 6.

37

--- end of page=37 ---
## Página 39

**Figura 6: Cobertura do sequenciamento de genoma completo das linhagens celulares, de acordo**
**com o tecido (nomenclatura do TCGA).** LUAD = adenocarcinoma pulmonar, BRCA = carcinoma
mamário invasivo, COAD = adenocarcinoma de cólon, OV = cistoadenocarcinoma mucinoso de ovário,
STAD = adenocarcinoma gástrico, SKCM = melanoma, LGG = glioma de baixo grau, DLBC = linfoma,
UCEC = carcinoma uterino, PAAD = adenocarcinoma pancreático, LIHC = carcinoma hepatocelular, ESCA
= carcinoma de esôfago, KIRP = carcinoma de células renais papilífero, SARC = sarcoma, BLCA =
carcinoma urotelial de bexiga. Para as análises descritas, tecidos contendo menos de 8 linhagens
tumorais foram agrupados na categoria “outros”.

Em seguida, demos início a uma _pipeline_ de alinhamento das sequências

contra o genoma humano de referência, condição necessária para a busca por

retroCNVs. Para isso, utilizamos o alinhador BWA-MEM (para mais detalhes, ver

Materiais e Métodos).

Para facilitar e automatizar parte da _pipeline_ de alinhamento, construímos um

_shell script_ (em anexo) que utiliza arquivos pareados de FASTq como entrada (no

nosso caso, o dados de WGS das linhagens celulares) e então os direciona ao

BWA-mem para, de fato, serem alinhados contra o genoma de humano de referência

(também acoplado ao _shell script_ ) . Em termos de _hardware_, utilizamos em média 12

processadores por vez em cada servidor. Os resultados dos alinhamentos formam

arquivos no formato SAM, os quais foram redirecionados ao _software_ Samtools

(opção View) para conversão de SAM para BAM (um formato comprimido, ~80%

38

--- end of page=38 ---
## Página 40

menor). Por linhagem, este processo demorou aproximadamente 9h, resultando em

BAMs de, em média, 95 GB para cada linhagem.

Somando-se a etapa de _download_ dos dois arquivos FASTq de cada linhagem,

ao alinhamento dos arquivos pareados, o pré-processamento de cada linhagem

demorou certa de 18h, o que totalizou aproximadamente 9 meses de processamento

e 56TB de dados diretos. Para otimização do tempo de processamento e do

gerenciamento de memória utilizada, estes processos foram automatizados e

divididos em grupos, de forma a ocorrerem continuamente entre linhagens de um

mesmo tecido, e paralelamente em servidores diferentes em relação a tecidos

diferentes. Após a finalização de ambas as etapas, os arquivos (BAM) foram avaliados

no tocante a sua integridade e conteúdo e os FASTq precursores foram deletados.

**4.2 Buscando por retroCNVs em 321 genomas de linhagens celulares.**

Após termos os alinhamentos contra o genoma de referência, demos início ao

passo fundamental deste projeto, a busca pelas retroCNVs. Para isso, utilizamos o

[programa sideRETRO, desenvolvido pelo nosso grupo (Miller et al. 2020). Com](https://paperpile.com/c/E1gbUN/k0Roi)

exceção do parâmetro –min-pts (número mínimo de pontos requeridos para a

formação de uma região densa), que foi modificado para 5, todos os outros

parâmetros foram mantidos no pré-definido ( _default_ ).

Novamente, através de automatização por _shell scripts_ (ver anexo) _,_ os arquivos

BAM eram passados como entrada para uma _pipeline_ que seguidamente realizava

os três comandos do sideRETRO: _process-sample, merge-call, make-vcf_ [(ver (Miller](https://paperpile.com/c/E1gbUN/k0Roi)

[et al. 2020)](https://paperpile.com/c/E1gbUN/k0Roi) para mais detalhes). Cada etapa gerou um arquivo de texto e um arquivo

de controle de execução (de " _log_ "), totalizando 1926 arquivos. Em média, o

processamento de cada arquivo BAM demorou 6h utilizando 12 processadores, o que

totalizou aproximadamente três meses contínuos de trabalho. Para otimização do

tempo de processamento, tais scripts foram rodados por tecido, logo após a

finalização do alinhamento de todas as linhagens daquele grupo, em paralelo com o

_download_ e alinhamento de outros grupos. Finalizado o processamento, por tecido,

os arquivos eram checados e então apenas os _logs_ e os arquivos com os resultados

39

--- end of page=39 ---
## Página 41

(arquivos no formato VCF) eram armazenados. Aqui vale ressaltar que algumas vezes

enfrentamos imprevistos e quedas de processamento, o que demandou um trabalho

constante de acompanhamento destes processos.

Após esse processo, chegamos aos resultados de retroCNVs. Primeiro, com os

parâmetros escolhidos, obtivemos 1103 eventos (441 eventos distintos, ver abaixo) de

retroCNVs distribuídos ao longo das diversas linhagens (Figura 7). Nota-se que

linhagens de alguns tecidos, como esôfago (ESCA) e mama (BRCA), possuem mais

retroCNVss quando comparados às linhagens de outros tecidos (Figura 7B). Vale

ressaltar que, o grande número de linhagens tumorais de pulmão (LUAD; Figura 7A),

em contraste com o pequeno intervalo de distribuição do número de retrocópias por

linhagem, em torno de 3, demonstra que de fato essas tendências dependem do

tecido e não são decorrentes dos diferentes volumes de linhagens, por tecido,

disponíveis para análise.

**Figura 7:** **Distribuição de linhagens tumorais e suas retrocópias não fixadas por tecido.** A) Barplot
mostrando o número de linhagens tumorais por tecido, de acordo com a classificação de tumores do
TCGA. B) Boxplot mostrando a distribuição do número de retrocópias não fixadas por tecido. ESCA=
Carcinoma de Esofago, BRCA = Carcinoma de mama, STAD = adenocarcinoma gástrico, OV =
cistoadenocarcinoma mucinoso de ovário, SKCM = melanoma, LUAD = adenocarcinoma pulmonar, LIHC
= carcinoma hepatocelular, DLBC = linfoma, COAD = adenocarcinoma de cólon, UCEC = carcinoma
uterino, PAAD = adenocarcinoma pancreático, LGG = glioma de baixo grau. Para as análises descritas,
tecidos contendo menos de 8 linhagens tumorais foram agrupados na categoria “other/outros”.

40

--- end of page=40 ---
## Página 42

No sentido de separar os eventos somáticos e polimórficos, realizamos uma

análise comparativa utilizando como parâmetros as coordenadas da inserção

(cromossomo e posição), assim como o gene parental. Para isso construímos um

_script_ na linguagem _Python._ Comparando-se os eventos entre linhagens,

identificamos 441 eventos únicos, dentre eles, 44 eventos potencialmente

polimórficos devido à sua presença em diversas linhagens (ver discussão abaixo para

mais detalhes).

Em seguida, utilizamos dados de retroCNVs (609 eventos) identificados em

dados de WGS de ~2500 indivíduos do projeto 1000 Genomes

[(https://www.internationalgenome.org/; Figura 6). Estes dados foram gerados por](https://www.internationalgenome.org/)

outro aluno do grupo do Dr. Pedro A F Galante, o Dr. Thiago Miller, mas ainda não foi

publicado. Dentre os 441 eventos de retroCNVs encontrados nas linhagens tumorais,

38 eventos foram encontrados dentre os indivíduos do 1000 Genomes. Destes 38, 20

haviam sido previamente encontrados entre linhagens diferentes.. Porém, o grupo

mais importante aqui são 379 eventos de retroCNVs remanescentes, isto é, aqueles

encontrados exclusivamente em uma única linhagem celular. Dado a unicidade e

exclusividade deste eventos, consideramos-os como sendo potencialmente

somáticos. A Figura 8 resume tais resultados.

41

--- end of page=41 ---
## Página 43

**Figura 8: RetroCNVs somáticas e polimórficas.** Diagrama de Venn destacando as sobreposições de
eventos polimórficos entre o banco de dados 1000 Genomes e as linhagens tumorais. No total,
identificamos 379 retroCNVs (potencialmente) somáticas e 62 (18+20+24) polimórficas.

**4.3 Investigando certas características das retroCNVs somáticas**

Após selecionarmos as retroCNVs (potencialmente) somáticas, seguimos uma

série de análises para investigar algumas características, primeiro de forma ampla e

global, desta duplicatas gênicas. Primeiro, verificamos a densidade das retroCNVs por

cromossomo. Como esperado, cromossomos maiores, ou seja, com maior área,

possuem um maior número de inserções de retrocópias (Figura 9). Também

encontramos cromossomos com mais (chr17, 11, e 8) e outros com menos (chrX, Y, 14

e 13). Acreditamos que, por exemplo, o chr17, por ter uma elevada densidade gênica

[(Zody et al. 2006), o que deixaria menos regiões, em média, compactadas e](https://paperpile.com/c/E1gbUN/dOTY)

inacessíveis para receberem retroCNVs. Já os cromossomos sexuais, como o X e Y, por

não serem autossômicos e não andarem em pares, pode acumular menos eventos

do que outros cromossomos. Um outro caso interessante é o do cromossomo 8, que

destaca-se pelo alto número de inserções de retroCNVs. Ao analisarmos estas

inserções com maior detalhe, notamos que estas se originam principalmente de 3

linhagens específicas: HCC1954 e HCC1419 de mama, e SCKC21H de pulmão. Nas duas

primeiras linhagens as inserções concentram-se principalmente entre a porção

média do braço longo do cromossomo, entre 82M e 110M pb, enquanto na linhagem

de pulmão, foram identificadas retroCNVs ao longo de toda extensão do

cromossomo. Selecionamos estes casos para uma análise mais aprofundada dos

genes parentais e posição de inserção.

42

--- end of page=42 ---
## Página 44

**Figura 9: Densidade de inserções de retrocópias por cromossomo.** No eixo x temos o tamanho dos
cromossomos e no eixo Y o número de eventos de retroCNVs somáticos **.** Em cinza claro, temos o
intervalo de confiança do modelo, onde a linha de regressão real pode variar.

Em seguida, realizamos uma análise integrada da posição de inserção das

retroCNVs somáticas no genoma (Figura 10). Também como era relativamente

esperado, foi identificado um maior número de inserções em regiões intrônicas, já

que estas regiões estão abertas para transcrição e são proporcionalmente muito

maiores que as regiões exônicas. Com isso, essas regiões estão mais passíveis de

receberem eventos de inserção de retroCNVs. Em seguida, regiões intergênicas, as

quais quando interrompidas por uma inserção não costumam alterar a expressão de

genes (à exceção de inserções em regiões promotoras, classe Near UP), possuíam o

maior número de retrocópias. Em seguida, em ordem decrescente em termos de

número de retroCNVs, estão as regiões não traduzidas (classificação que também

inclui a totalidade de genes não codificadores, como os lncRNAs). Considerando as

regiões de menor extensão e cuja alteração da sequência pode influenciar

43

--- end of page=43 ---
## Página 45

diretamente a expressão gência, processamento do transcrito ou mesmo as regiões

proteicas, temos as regiões próximas às extremidades do gene, que contém

sequências promotoras (near up - 2000 pb a montante), as regiões posteriores ao

término do genes (near down - 2000 pb a jusante) e as regiões codificadoras (CDS).

**Figura 10: Frequência de inserções de retrocópias somáticas de acordo com a região genômica.**
Near up: Inserção à montante do início do gene; Near down: Inserção à jusante do final do gene; CDS
( _Coding Sequence_ ): inserção em uma região exônica do gene; UTR ( _Untranslated Region_ ): Inserção em
região não traduzida do gene; Intergenic: Inserção em região entre genes; Intronic: Região em inserção
intrônica de um gene.

​ Por fim, também analisamos a distribuição de retrocópias somáticas por

tecido de origem das linhagens celulares, dentre aquelas que apresentam pelo

menos uma inserção somática (Figura 11). Assim como na Figura 7, nota-se que o

número de inserções aparenta uma certa tendência de acordo com o tecido de

origem da linhagem. Aproximadamente 70% das linhagens tumorais de pulmão

(LUAD) possuem pelo menos um eventos de retrocópia (Figura 12), porém mantendo

a tendência de baixo número de inserções, enquanto linhagens de mama (BRCA) e

esôfago (ESCA), em sua maioria, possuem pelo menos um evento de inserção

somática, com alta frequência de ocorrência de mais de um evento por linhagem

desses tecidos. Em comparação com o gráfico com todos os eventos, por tecido, na

44

--- end of page=44 ---
## Página 46

análise específica de inserções somáticas, linhagens de tumores do sistema nervoso

central (LGG) e tumores líquidos (linfoma: DLBC) passam a ter destaque.

**Figura 11: Número de retroCNVs por linhagem, segundo agrupamento de origem tumoral (descrito**
**acima).** A) Barplot mostrando o número total de retroCNVs identificadas por tecido primário, de acordo
com a classificação do TCGA (ver Figura 6 para detalhes dos acrônimos). B) Boxplot mostrando a
distribuição do número de retrocópias por tecido, dentre as linhagens que possuem pelo menos uma
inserção somática de retroCNV.

45

--- end of page=45 ---
## Página 47

**Figura 12: Frequência de linhagens com pelo menos um evento detectado no sideRETRO, segundo**
**agrupamento de origem tumoral.**

**4.4 Relacionando os eventos de retroCNVs com atividade da linhagem L1**

​ Devido à criação de retroCNVs a partir da atividade, em _trans_, da maquinaria

enzimática codificada a partir do elemento transponível LH1, supõe-se que a

atividade deste elemento pode estar relacionada com a frequência de retroCNVs nos

diferentes tecidos e linhagens. Com o intuito de avaliar essa hipótese, alguns

arquivos bam dos tecidos com maior frequência de ocorrência de retroCNVs foram

selecionados para chamada de eventos de LINE1, possibilitando a comparação direta

entre retroCNVs e inserções de L1.

Após ordenação e indexação dos arquivos bam selecionados, estes foram

[então utilizados como input do algoritmo MELT (Gardner et al. 2017) (Mobile](https://paperpile.com/c/E1gbUN/aBOP)

Element Locator Tool), um algoritmo capaz de identificar inserções de diferentes

46

--- end of page=46 ---
## Página 48

elementos transponíveis em dados de genoma completo. Para esta análise, apenas o

módulo de LINE1 foi utilizado.

**Tabela 2: Resultados referentes à comparação entre número de retroCNVs por linhagem e número**
**de inserções** _**de novo**_ **de L1, segundo o MELT.** Comparação, lado a lado, das 5 linhagens com mais
eventos de retroCNV (à esquerda) segundo o sideRETRO, contra as 5 linhagens com menos eventos de
retroCNV (à direita), para o mesmo tecido.

Ao comparar os resultados da Tabela 2, percebemos que, para a maior parte

dos tecidos (estômago, ovário e pulmão), a média de inserções _de novo_ de L1 nas

linhagens com mais eventos de retroCNVs (à esquerda) é menor do que a média de

inserções _de novo_ de L1 nas linhagens com menos inserções de retroCNVs. Este

resultado aponta para uma preferência lógica da maquinaria enzimática de L1 em

seguir, de forma mutuamente exclusiva, uma rota de captura de mRNAs _in trans_

(gerando retroCNVs) ou _in cis_ (se auto duplicando).

Ainda assim, nossos achados apontam para uma alta atividade de L1, seja em

_trans_ (copiando elementos (mRNA) não autônomos) ou _cis_ (copiando a sí próprio).

Tal achado concorda com estudos já publicados que apontam uma maior atividade

47

--- end of page=47 ---
## Página 49

de L1 em tumores devido a uma frequente hipometilação de suas regiões

[promotoras diante da desregulação epigenética em células neoplásicas (Xiao-Jie et](https://paperpile.com/c/E1gbUN/HlK8)

[al. 2016). A expressão somática de L1 pode ser, também, considerada um](https://paperpile.com/c/E1gbUN/HlK8) _hallmark_ do

[câncer, devido à sua repetida identificação em tumores malignos (Rodić et al. 2014),](https://paperpile.com/c/E1gbUN/TOKi)

cujos eventos, em troca, também contribuem para o aumento da instabilidade

genômica da célula. Para além das mutações _passengers_, eventos decorrentes da

atividade de retrotransposição de L1 também relacionam-se à tumorigênese

[(Rodriguez-Martin et al. 2020; Burns 2017), situação na qual a atividade de L1 não](https://paperpile.com/c/E1gbUN/vzQPB+Fpqr)

apenas pode promover uma mutação _driver_, como também contribuir com outras

variações fora de _cancer genes_ ou de regiões reguladoras destes genes.

**4.5 Investigando os genes parentais de eventos somáticos**

Considerando os genes parentais, espera-se que genes altamente expressos,

ou seja, que possuem maior disponibilidade de mRNA para captura pela maquinaria

(enzimas de retrotransposição) de L1, sejam mais relacionados a eventos de

duplicação. De fato, como pode-se ver pela Figura 13, considerando um mesmo

tecido, os genes que foram retrocopiados (genes parentais) possuem uma tendência

de ter expressão mais alta do que todos os outros genes que não apresentam

evidência de retro duplicação naquele tecido.

48

--- end of page=48 ---
## Página 50

**Figura 13: Comparação do perfil de expressão gênica de todos os genes de um tecido e os genes**
**parentais relacionados a seus eventos.** As unidades de expressão foram expressas em logaritmo de
base 2 da contagem em TPM, acrescida de 1.

​

Essa alta expressão de genes parentais também relaciona-se com a via na qual

aquele gene está envolvido. Gene de expressão ampla (do Inglês, _House-keeping_

_genes_ ), isto é, genes normalmente relacionados com a manutenção da célula e de

seu ciclo de vida, são genes altamente expressos na maioria dos tecidos e tipos

celulares, e, portanto, mais prováveis de apresentarem eventos de retrotransposição.

Em seguida, resolvemos investigar as possíveis funcionalidades dos genes

retrocopiados. Para isso, realizamos análise de ontologia gerada pelo projeto Gene

Ontology (GO). Investigamos os processos biológicos (BP) destes genes. A lista de

49

--- end of page=49 ---
## Página 51

[GO-BP Terms foi gerada utilizando o ShinyGo (Ge, Jung, and Yao 2020) e o Revigo](https://paperpile.com/c/E1gbUN/5IvZ)

[(Supek et al. 2011) foi utilizado para aglutinar termos do mesmo ramo funcional.](https://paperpile.com/c/E1gbUN/mSGM)

Na Figura 14 e na Figura 15 temos a representatividade dos processos

biológicos aos quais os genes parentais estão relacionados e sua representatividade

entre os eventos. Primeiro, podemos observar uma alta interconectividade de termos

na Figura 14, e muitos dos termos associados a processos biológicos de manutenção

celular. Também podemos ver (Figura 15) um enriquecimento de vias relacionadas à

manutenção do ambiente celular e também de vias relacionadas à resposta ao

estresse.

**Figura 14. Representação gráfica da similaridade dos termos GO considerando a lista de genes**
**parentais de eventos somáticos.** O tamanho da bolha representa a frequência de anotação do termo
GO e a intensidade da cor reflete o _Fold Enrichment_ .

​ Uma via interessante que apareceu enriquecida entre os dados analisados foi

a via de morfogênese do broto ureteral, via envolvida na formação dos rins. Essa via

está principalmente relacionada com vias de morfogênese. Ambos os genes com

maior frequência de retrotransposição envolvidos com essa via, os genes MYC e

CTNNB1, são proto oncogenes.

50

--- end of page=50 ---
## Página 52

O gene MYC, um gene conhecido por estar envolvido com o processo de

[oncogênese (Dang 2012), apresentou 4 eventos de retrotransposição, todos em](https://paperpile.com/c/E1gbUN/o2Wu)

linhagens distintas (3 de pulmão e 1 de estômago). Já o gene CTNNB1, um gene com

[superexpressão em câncer, principalmente no câncer gástrico (Suriano et al. 2005),](https://paperpile.com/c/E1gbUN/J196)

também apresentou 4 eventos de retroCNVs, porém todos na mesma linhagem de

estômago (KATOIII).

**Figura 15: Representação gráfica das representatividade dos Termos GO considerando a lista de**
**genes parentais de eventos somáticos.** O tamanho do quadro é proporcional ao Fold Enrichment do
termo na amostra de genes parentais de eventos somáticos.

**4.6 Investigando os genes** _**host**_ **de eventos somáticos**

**​** Assim como os genes parentais, espera-se que eventos de retrotransposição

estejam mais ligados a inserções em loci genômicas altamente transcritos (genes

altamente expressos), já que esses, para sua transição, frequentemente

encontram-se em estado de cromatina relaxada e portanto mais facilmente aptos a

receber um eventos de inserção genômica.

51

--- end of page=51 ---
## Página 53

​ Essa hipótese pode ser confirmada na Figura 16, a qual ilustra que, de

maneira geral, existe um nível de expressão mais elevado dos genes _host_ do que a

expressão média de um gene expresso naquele tecido. Entretanto, ao olharmos com

mais detalhamento a linhagem celular específica com o evento, dependendo da

posição de inserção da retrocópia no gene _host_ com relação, por exemplo, a

localização em CDS, pode ocorrer um distúrbio da expressão daquele gene, como é o

caso de ambos os eventos exônicos detectados em linhagens de câncer de mama

(Figura 17).

**Figura 16: Comparação do perfil de expressão gênica de todos os genes de um tecido e os genes**
**hospedeiros relacionados a seus eventos.** As unidades de expressão foram expressas em logaritmo de
base 2 da contagem em TPM, acrescida de 1.

52

--- end of page=52 ---
## Página 54

**Figura 17: Expressão gênica de linhagens com e sem eventos de retroCNVs.** A) Perfil de expressão
(em TPM) em linhagens tumorais de mama com (ponto vermelho) e sem (todos os outros) inserções
exônicas de retroCNVs.

**4.7 Validação dos eventos de retroCNVs em linhagens celulares**

Visando a validação em laboratório de eventos identificados pelo sideRETRO,

algumas linhagens foram selecionadas para extração de DNA e posterior reação de

PCR e Sequenciamento Sanger (Figura 18). Os procedimentos de validação em

laboratório foram realizados pelo aluno Lucas Gomes, orientado pela Dra. Paula

Fontes do Hospital Sírio Libanês.

53

--- end of page=53 ---
## Página 55

**Figura 18: Fluxo de seleção de amostras e eventos para validação.**

Das 329 linhagens inicialmente identificadas para análise, após filtro de

qualidade dos arquivos FASTA (retenção de 8 linhagens) e posterior filtro dos eventos

identificados pelo sideRETRO (retenção de 4 linhagens), 317 potenciais linhagens

permaneceram.

Destas 317 linhagens, 145 apresentaram eventos somáticos. Ao verificarmos os

estoques de linhagens do Hospital Sírio Libanês, 5 linhagens dentre as analisadas

estavam disponíveis para cultura. As culturas celulares destas 5 linhagens foram

realizadas em paralelo ao desenho dos _primers_ para seus eventos.

Destas 5 linhagens potenciais para validação, a linhagem FADU não

apresentou cultura celular viável. Já as linhagens SW480 e UACC893 apresentaram

PCR insatisfatória devido à inserção em locais de alta repetição e portanto com

pouca qualidade de amplificação. Desta forma, as validações seguiram com as

linhagens ZR751 e HCC1954 (Tabela 3).

54

--- end of page=54 ---
## Página 56

**Tabela 3: Dados complementares dos eventos validados em laboratório.**

|Id|Linhagem|Chr|HG|Contexto|Posição|PG|Genótipo|
|---|---|---|---|---|---|---|---|
|1|ZR751|16|DERPC<br>/CHTF8|Exonic|69.118.891|BCL2L14|Heterozigoto|
|2|HCC1954|8|-|Intergenico|110.510.786|RACK1|Heterozigoto|
|3|HCC1954|8|-|Intergenico|110.881.701|RACK1|Heterozigoto|
|4|HCC1954|8|-|Intergenico|111.694.761|RACK1|Heterozigoto|

**4.7.1 Validação do evento da linhagem ZR751**

Como primeiro evento de validação, foi avaliada a inserção _antisense_ do gene

BCL2L14, do cromossomo 12, no cromossomo 16 da linhagem ZR751, a partir do

último éxon dos genes sobrepostos DERPC e CHTF8 (Figura 19A). Pela visualização

[do IGV (Robinson et al. 2011) (Figura 19B), nota-se alta cobertura do alinhamento até a](https://paperpile.com/c/E1gbUN/1mMm)

posição de inserção do evento, a partir da qual temos um caimento da cobertura de

alinhamento, indicação de um evento mutagênico heterozigoto. Entre os reads

alinhados, destaca-se, em roxo, os _reads_ (com alinhamento suplementar ou não)

cujos pares encontram-se no cromossomo 12. Em vermelho, destaca-se os reads

cujo par encontra-se no cromossomo 16, porém em sentido diferente do esperado.

#### **A** **B**

55

--- end of page=55 ---
## Página 57

**Figura 19: Representação do gene hospedeiro da linhagem ZR751 e os reads alinhados no ponto de**
**inserção.** A: Visualização da representação gráfica do gene DERPC/CHTF8 pelo USC Genome Browser.
B: Visualização pelo IGV dos alinhamentos no arquivo BAM de WGS da linhagem ZR751 no evento

validado. As duas barras inferiores pretas pequenas são os _primers_ referências desenhados.

​ Para validação do ponto de inserção, foram desenhados _primers_ que

flanqueiam a região da inserção ( _Primers_ R_ref_1 e R_rec_1), de modo que se espera,

na PCR, uma amplificação da sequência referência - sem a inserção -, pelo

cromossomo sem alteração genômica, e uma segunda amplificação contendo o

evento de inserção, caso o mesmo apresentasse um tamanho passível de

amplificação (Figura 20). Por fim, um _primer_ foi desenhado dentro do evento de

retrocópia (R_rec_1), esperando-se uma amplificação da posição de inserção,

conforme apresentado na Figura 20 e 21.

**Figura 20: Representação do evento de validação da linhagem ZR751 e dos** _**primers**_ **desenhados.**
Representação gráfica dos alinhamentos identificados no evento de inserção no gene DERPC/CHTF8,
no cromossomo 16, por uma sequência do cromossomo 12, em sentido contrário à referência. Abaixo da
representação da inserção, encontram-se as representações dos _primers_ desenhados.

**Figura 21: Representação do gene parental, no cromossomo 12, do evento de validação da linhagem**
**ZR751.** Visualização da representação gráfica do gene BCL2L14 pelo UCSC Genome Browser, com
destaque, em vermelho, do _primer_ desenhado nesta sequência.

56

--- end of page=56 ---
## Página 58

​ Em primeiro momento, a reação de PCR com os _primers_ referência (F_ref_1 e

R_ref_1) geraram amplificação de uma banda de 226pb para as linhagens controle

(linfócitos saudáveis) e para a linhagem ZR751, como esperado. O controle negativo

(NTC) não gerou amplificação. Ao sequenciar, com o método de Sanger, este produto

de PCR, foi obtido um fragmento com 100% de identidade com a sequência

[esperada no cromossomo 16, de acordo com a ferramenta BLAT (“UCSC Genome](https://paperpile.com/c/E1gbUN/zJV5)

[Browser Home,” n.d.).](https://paperpile.com/c/E1gbUN/zJV5)

Já a PCR utilizando o _primer forward_ referência (F_ref_1) e o _primer reverse_

desenhado sobre a retrocípia (R_rtc_1),gerou amplificação exclusivamente na

linhagem ZR751. A existência de ambas as bandas na linhagem ZR751 reafirma a

heterozigose do evento, como descrito no _output_ gerado pelo sideRETRO. O

sequenciamento deste fragmento possuía 146pb (pares de base), das quais do

nucleotídeo 2 até o 118 há uma identidade em 100% com o cromossomo 16,

terminando na posição apontada como ponto de inserção (69.118.891), dentro do

gene CHTF8/DERPC; enquanto do nucleotídeo 117 a 142, há identidade em 100% com

- cromossomo 12, na fita retardada, região intrônica do gene BCL2L14 (Figuras 22 e

23).

**Figura 22: Eletroferograma do Sequenciamento de Sanger do evento 1, do amplicon gerado pela**
**PCR utilizando os** _**primers**_ **F_ref_1 e R_rec_1.** Fragmento referente à PCR contendo _primer forward_ no
cromossomo referência e _primer reverse_ dentro da retrocópia, sequenciado a partir do _primer forward_ .

57

--- end of page=57 ---
## Página 59

**Figura 23: Alinhamento no BLAT do Sequenciamento Sanger do evento 1, utilizando os** _**primers**_
**F_ref_1 e R_rec_1, sequenciado a partir do** _**primer forward**_ **.** Fragmento referente à PCR contendo
_primer forward_ no cromossomo referência e _primer reverse_ dentro da retrocópia.

O sequenciamento Sanger deste mesmo amplicon, a partir do _primer reverse_,

ancorado internamente na retrocópia, gerou uma sequência de 143 pb, das quais do

nucleotídeo 1 ao 137 houve identidade em 99.3% com o cromossomo 16, terminando

próxima à posição de inserção apontada pelo sideRETRO, no nucleotídeo 69.118.889

do cromossomo 16 (Figura 24).

58

--- end of page=58 ---
## Página 60

**Figura 24: Alinhamento no BLAT do Sequenciamento Sanger do evento 1, utilizando os** _**primers**_
**F_ref_1 e R_rec_1, sequenciado a partir do** _**primer reverse**_ **.** Fragmento referente à PCR contendo
_primer forward_ no cromossomo referência e _primer reverse_ dentro da retrocópia.

**4.7.2 Validação dos eventos da linhagem HCC1954**

Os eventos 2, 3 e 4, da linhagem HCC1954, possuem pontos de inserções

próximos e foram gerados a partir de um mesmo gene parental, o RACK1, apontando

para uma complexa estrutura de recombinações. A região do cromossomo 8, onde

ocorreram as inserções, é uma região intergênica, enquanto o gene parental RACK1

(Figura 25), está hospedado no cromossomo 5.

**Figura 25: Representação do gene parental, no cromossomo 5, dos eventos de validação da**
**linhagem HCC1954.** Visualização da representação gráfica do gene RACK1 pelo UCSC Genome Browser.

Utilizando as informações posicionais providas pelo sideRETRO, foram

identificados os _splitted_ _reads_ associados a esses eventos, ou seja, os _reads_ que

encontram-se em cima da posição de inserção da retrocópia. A partir do

alinhamento suplementar dos _splitted reads_, pode-se identificar no gene parental

qual a sequência que encontra-se na junção retrocópia-cromossomo hospedeiro de

cada evento (Figura 26).

**Figura 26: Zoom dos últimos dois éxons do gene RACK1, com a representação do alinhamento**
**suplementar do** _**splitted read**_ **de cada evento da linhagem HCC1954.** Visualização da representação
gráfica do gene RACK1 pelo UCSC Genome Browser.

59

--- end of page=59 ---
## Página 61

Nota-se, assim, que as regiões genômicas sequenciais ao ponto de inserção

dos eventos são regiões exônicas do gene RACK1, com exceção do evento_2, o qual

pode ser uma possível região exônica de um transcrito alternativo ainda não

anotado. Além disso, apesar das inserções terem ocorrido no sentido _sense_, a ordem

dos eventos não segue a linearidade do cromossomo, indicação de uma possível

recombinação da região após a ocorrência do evento de retrotransposição.

A partir da análise dos alinhamentos anormais e informações providas pelo

sideRETRO, estima-se que o cromossomo 8 da linhagem HCC1954 possui, na região

de 110.510.000 - 111.800.000 nt, uma estrutura simplificada como a representada na

Figura 27.

**Figura 27: Representação da estrutura do cromossomo 8 da linhagem HCC1954, entre as regiões**
**110.510.000 - 111.800.000 nt.** A partir dos _splitted reads_, pode-se identificar o ponto de inserção,
evidenciado pelo encontro do cromossomo 5 com o 8. A partir dos alinhamentos suplementares e dos
_reads_ em cromossomos discordantes, pode-se determinar a região do cromossomo 5 da qual as
sequências inseridas derivaram (região entre os últimos 2 exons, de ~181.242.000 - 181.244.000 )

Para a identificação e caracterização dos 3 eventos da HCC1954 em laboratório,

foram desenhados _primers_ utilizando-se de duas estratégias: Na primeira, os _primers_

são desenhados no cromossomo hospedeiro, em volta da posição de inserção, os

quais devem gerar amplificação da sequência referência no controle (linhagem

HCC1954BL, linfócitos B derivados do mesmo paciente da linhagem tumoral) e no

cromossomo sem a inserção. Caso a inserção não tenha tamanho extenso, esse par

de _primers_ pode também gerar a amplificação da região com inserção. De segunda

estratégia, um _primer_ referência é combinado com um _primer_ desenhado sobre a

60

--- end of page=60 ---
## Página 62

retrocópia, a partir de alinhamentos suplementares dos _splitted reads_ ou de _reads_

com pareamentos em cromossomos diferentes (Figura 28).

**Figura 28: Representação da estratégia de** _**primers**_ **utilizada na amplificação dos eventos da**
**linhagem HCC1954.** A primeira estratégia de desenho de _primers_ visava a amplificação a partir de
regiões de referência ( _Primer_ _Forward_ Referência - F_ref, _Primer Reverse_ Referência - R_ref). A segunda
estratégia visava a combinação de um dos _primers_ de referência com um _primer_ que alinha-se
internamente na retrocópia (R/F_rec).

​ Na amplificação de PCR do evento 2, utilizando a primeira estratégia ( _primers_

F_ref_2 + R_ref_2), o gel de eletroforese indicou amplificação da região referência

tanto na linhagem controle quanto na linhagem tumoral da HCC1954, como

esperado. A partir da PCR com a segunda estratégia ( _primers_ F_rec_2 e R_ref_2),

apenas a linhagem tumoral HCC1954 produziu um produto de amplificação.

​ O produto de amplificação da segunda estratégia foi então sequenciado por

Sanger. O sequenciamento utilizando o _primer forward_ (F_rec_2), ancorado na

retrocópia, gerou uma sequência de 180 nucleotídeos, com 100% de identidade na

região esperada do cromossomo 8, entre os nucleotídeos 5 e 147, iniciando a partir do

ponto de inserção 110.510.788 (Figura 29). A amplificação apenas no cromossomo 8 é

61

--- end of page=61 ---
## Página 63

devido ao desenho do _primer_ próximo ao ponto de inserção, oque permitiu um

sequenciamento de qualidade apenas na parte após o ponto de inserção, ou seja,

unicamente do cromossomo 8.

#### **A** **B** **C**

**Figura 29: Resultado do sequenciamento de Sanger do produto de amplificação da segunda**
**estratégia (** _**primer**_ _**forward**_ **ancorado na retrocópia e o** _**reverse**_ **ancorado na sequência referência),**
**do evento 2, utilizando o** _**primer forward**_ **da reação.** A: Eletroferograma do Sequenciamento de
Sanger da amplificação, utilizando o _primer forward_ ancorado na retrocópia. B: Resultado do
alinhamento BLAT deste sequenciamento, evidenciando a identidade da sequência com o cromossomo
8. C: Representação deste alinhamento no genoma de referência, pelo UCSC Genome Browser.

62

--- end of page=62 ---
## Página 64

Já o sequenciamento Sanger a partir do _primer reverse_ (R_ref_2) apresentou

identidade 100% com o cromossomo 8, do nucleotídeo 5 até o 147 (finalizando na

posição 110.510.787 - devido ao sentido _antisense_ do alinhamento), e 100% de

identidade com o cromossomo 5 do nucleotídeo 145 até o 188 (iniciando no

nucleotídeo 181.242.663), permitindo assim a confirmação do ponto de inserção e a

transição do cromossomo 8 ao 5 (Figura 30).

#### **A** **B**

**Figura 30: Resultado do sequenciamento de Sanger do produto de amplificação da segunda**
**estratégia (** _**primer**_ _**forward**_ **ancorado na retrocópia e o** _**reverse**_ **ancorado na sequência referência),**
**do evento 2, utilizando o** _**primer reverse**_ **da reação.** A: Eletroferograma do Sequenciamento de Sanger
da amplificação, utilizando o _primer reverse_ ancorado no cromossomo 8. B: Resultado do alinhamento
BLAT deste sequenciamento, evidenciando identidade em parte com o cromossomo 8 e finalizando no
cromossomo 5

370k nucleotídeos à frente do evento 2, encontra-se o evento 3. Assim como

no evento 2, as corridas de PCR do evento 3, em gel de eletroforese, indicaram

amplificação no controle e na linhagem tumoral ao utilizar a estratégia 1 ( _Primer_

F_ref_3 e R_ref_3), enquanto a amplificação com a segunda estratégia de _primers_

( _Primer_ F_rec_3 e R_ref_3) indicou amplificação apenas na linhagem HCC1954

tumoral.

63

--- end of page=63 ---
## Página 65

A partir do _amplicon_ gerado pela segunda estratégia de _primers_, foram

realizados dois sequenciamentos Sanger. O primeiro sequenciamento (Figura 31),

utilizando o _primer forward_ ancorado na retrocópia (F_rec_3), gerou uma sequência

de 124 pb, com identidade em 99% com o cromossomo 5, do nucleotídeo 1 ao 98. O

final do sequenciamento coincide com o ponto de quebra apontado pelos _splitted_

_reads_, no nucleotídeo 181.243.767 do cromossomo 5.

#### **A** **B** **C**

**Figura 31: Resultado do sequenciamento de Sanger do produto de amplificação da segunda**
**estratégia (** _**primer**_ _**forward**_ **ancorado na retrocópia e o reverse ancorado na sequência referência),**
**do evento 3, utilizando o** _**primer forward**_ **da reação.** A: Eletroferograma do Sequenciamento de
Sanger da amplificação, utilizando o _primer_ reverse ancorado no cromossomo 8. B: Resultado do
alinhamento BLAT deste sequenciamento, evidenciando identidade em parte com o cromossomo 5 .C:
Representação deste alinhamento no genoma de referência, pelo UCSC Genome Browser.

O sequenciamento do mesmo _amplicon_, utilizando o _primer_ reverse

ancorado no cromossomo 8, produziu uma sequência de 143 pb, com 100% de

64

--- end of page=64 ---
## Página 66

identidade com o cromossomo 5, do nucleotídeo 4 ao 143, terminando na posição

181.243.757, ligeiramente depois do ponto de inserção no sentido _antisense (_ Figura

32 _)._

#### **A** **B**

**Figura 32: Resultado do sequenciamento de Sanger do produto de amplificação da segunda**
**estratégia (** _**primer**_ _**forward**_ **ancorado na retrocópia e o** _**reverse**_ **ancorado na sequência referência),**
**do evento 3, utilizando o** _**primer reverse**_ **da reação.** A: Eletroferograma do Sequenciamento de Sanger
da amplificação, utilizando o _primer reverse_ ancorado no cromossomo 8. B: Resultado do alinhamento
BLAT deste sequenciamento, evidenciando identidade com o cromossomo 5.

​ Por fim, o evento 4, 813k pb à frente do evento 3, destaca-se entre os eventos

da linhagem HCC1954 por apresentar um fragmento do transcrito do gene RACK1

que antecede os fragmentos identificados nas inserções dos eventos 2 e 3, oque

pode indicar uma recombinação da região após a retrotransposição por LINE1, ou,

65

--- end of page=65 ---
## Página 67

até mesmo, por ela provocada, como já documentado em outros estudos

[(Rodriguez-Martin et al. 2023; Cooke et al. 2014).](https://paperpile.com/c/E1gbUN/Phb7+x8wVH)

​ Assim como nas reações de PCR anteriores, a PCR utilizando os _primers_ da

primeira estratégia (F_ref_4 e R__ref_4) produziram amplicons tanto na linhagem

HCC194BL quanto na HCC1954; enquanto os _primers_ da segunda estratégia (F_ref_4

e R_rec_4) produziram amplicons apenas na linhagem tumoral HCC1954. Este último

amplicon foi então sequenciado por Sanger.

​ O sequenciamento de Sanger utilizando o _primer forward_ (F_ref_4) produziu

uma sequência de 135 pb, com identidade 99,2% do nucleotídeo 1 ao 112, terminando

no nucleotídeo 111.684.761 do cromossomo 8, posição apontada como ponto de

inserção pelo sideRETRO (Figura 33). O restante da sequência, do nucleotídeo 114 ao

135, apresentou identidade 100% com o cromossomo 5, a partir do nucleotídeo

181.242.308 do gene RACK1, como esperado.

#### **A**

66

--- end of page=66 ---
## Página 68

#### **B**

.

**Figura 33: Resultado do sequenciamento de Sanger do produto de amplificação da segunda**
**estratégia (** _**primer**_ _**forward**_ **ancorado na retrocópia e o** _**reverse**_ **ancorado na sequência referência),**
**do evento 4, utilizando o** _**primer forward**_ **(F_ref_4) da reação.** A: Eletroferograma do Sequenciamento
de Sanger da amplificação, utilizando o _primer forward_ ancorado no cromossomo 8. B: Resultado do
alinhamento BLAT deste sequenciamento, evidenciando identidade em parte com o cromossomo 8 e

finalizando no cromossomo 5 . C: Representação deste alinhamento no genoma de referência .

​ O sequenciamento Sanger deste mesmo _amplicon_, utilizando o _primer_

_reverse_ (R_rec_4), ancorado na retrocópia, apresentou artefatos de sequenciamento

no início da sequência, comprometendo sua resolução. Entretanto, o final da

sequência apresentou identidade com o cromossomo 8, com início no nucleotídeo 3

ao 136, com identidade de 100%, como pode ser observado na Figura 34.

#### **A**

67

--- end of page=67 ---
## Página 69

#### **B**

**Figura 34: Resultado do sequenciamento de Sanger do produto de amplificação da segunda**
**estratégia (** _**primer**_ _**forward**_ **ancorado na retrocópia e o** _**reverse**_ **ancorado na sequência referência),**
**do evento 4, utilizando o** _**primer reverse**_ **(F_rec_4) da reação.** A: Eletroferograma do Sequenciamento
de Sanger da amplificação, utilizando o _primer reverse_ ancorado no cromossomo . B: Resultado do
alinhamento BLAT deste sequenciamento, evidenciando identidade em parte com o cromossomo 8 e
finalizando no cromossomo 5 .

68

--- end of page=68 ---
## Página 70

## CONCLUSÕES

​ Através deste projeto, foi possível uma análise mais profunda e detalhada do

contexto de inserções de eventos de retrotransposição de mRNAs de genes

codificadores (retroCNVs) em linhagens celulares derivadas de diversos tipos de

cânceres. Aqui, trazemos _insights_ importantes sobre como esses eventos de

retroCNVs podem vir a criar variações em genes _drivers_ e/ou auxiliar no acúmulo de

mutações no genoma tumoral e portanto contribuir para a instabilidade deste

ambiente. Para tanto, houve a identificação de eventos de retrotransposição pelo

algoritmo sideRETRO, em dados de genoma completo de linhagens celulares

tumorais, totalizando 1103 eventos identificados, os quais foram classificados entre

polimórficos e somáticos, e os 379 eventos somáticos foram investigados em maior

detalhe.

Buscando correlacionar os dados dos eventos com informações de seus

tumores e atividade de L1 a eles relacionadas, nossos dados também apontam que é

possível encontrar, de forma mais comum, inserções somáticas em linhagens de

pulmão, esôfago e ovário, tumores que notoriamente são conhecidos por

[apresentarem maior atividade de L1 (Rodriguez-Martin et al. 2020), algo totalmente](https://paperpile.com/c/E1gbUN/vzQPB)

relacionado com as retroCNVs. No quesito contexto genômico, o número de

retrocópias por cromossomo tende a ser proporcional ao tamanho do mesmo, já que

uma maior extensão de fita oferece maior área potencial para a ocorrência da

inserção. Uma maior disponibilidade de fita, com a adição de estar relaxada para

transcrição, também explica uma ocorrência mais frequente de inserções em regiões

intrônicas de DNA. Inserções em regiões codificantes ou promotoras tendem a ser

menos frequentes devido ao distúrbio do frame de leitura do gene, causa que leva à

uma queda da expressão do gene hospedeiro, como verificado em eventos exônicos

de linhagens de mama.

​ Em relação aos genes parentais e genes hospedeiros de eventos de

retrotransposição, nota-se nas amostras um enriquecimento de genes relacionados à

manutenção do ambiente e processos celulares, genes esses que são mais expressos

em determinados tecidos e portanto são genes que estão frequentemente relaxados

69

--- end of page=69 ---
## Página 71

para a transcrição e que produzem mais mRNAs que podem vir a ser capturados e

retrotranspostos.

​ Por fim, considerando o objetivo de confirmação dos eventos por PCR e

sequenciamento Sanger, foi possível a verificação em laboratório da ocorrência de

um evento de retrotransposição, com identificação do ponto de inserção e

sequenciamento de um fragmento composto por gene hospedeiro e parte da

retrocópia anti-transposta. Acreditamos que com os demais eventos de validação,

será possível uma melhor compreensão da estrutura de eventos de

retrotransposição em linhagens celulares.

​ Em resumo, nossos achados demonstram como eventos de inserções de

retrocópias de genes codificadores (retroCNVs) ocorrem e são relativamente

frequentes em tumores, além de poderem dar contribuições funcionais para a

origem e manutenção de tumores malignos. Portanto, este trabalho traz mais um

elemento, as retroCNVs, para o conjunto de variações complexas do genoma tumoral

e a necessidade de elucidarmos tais variações de forma sistemática e completa.

​

​

70

--- end of page=70 ---
## Página 72

## REFERÊNCIAS

[Abyzov, Alexej, Rebecca Iskow, Omer Gokcumen, David W. Radke, Suganthi Balasubramanian,](http://paperpile.com/b/E1gbUN/luepZ)

[Baikang Pei, Lukas Habegger, 1000 Genomes Project Consortium, Charles Lee, and Mark](http://paperpile.com/b/E1gbUN/luepZ)
[Gerstein. 2013. “Analysis of Variable Retroduplications in Human Populations Suggests](http://paperpile.com/b/E1gbUN/luepZ)
[Coupling of Retrotransposition to Cell Division.”](http://paperpile.com/b/E1gbUN/luepZ) _Genome Research_ 23 (12): 2042–52.
[Adey, Andrew, Joshua N. Burton, Jacob O. Kitzman, Joseph B. Hiatt, Alexandra P. Lewis, Beth](http://paperpile.com/b/E1gbUN/okCVJ)

[K. Martin, Ruolan Qiu, Choli Lee, and Jay Shendure. 2013. “The Haplotype-Resolved](http://paperpile.com/b/E1gbUN/okCVJ)
[Genome and Epigenome of the Aneuploid HeLa Cancer Cell Line.”](http://paperpile.com/b/E1gbUN/okCVJ) _Nature_ 500 (7461):
[207–11.](http://paperpile.com/b/E1gbUN/okCVJ)
Anisimova, Maria. 2019. _[Evolutionary Genomics: Statistical and Computational Methods](http://paperpile.com/b/E1gbUN/8TLN5)_ .

[Springer New York.](http://paperpile.com/b/E1gbUN/8TLN5)
[Barreiro, Rodrigo Araujo Sequeira, Jorge Sabbaga, Benedito M. Rossi, Maria Isabel W. Achatz,](http://paperpile.com/b/E1gbUN/RfYR)

[Fabiana Bettoni, Anamaria A. Camargo, Paula F. Asprino, and Pedro A F Galante. 2022.](http://paperpile.com/b/E1gbUN/RfYR)
[“Monoallelic Deleterious MUTYH Germline Variants as a Driver for Tumorigenesis.”](http://paperpile.com/b/E1gbUN/RfYR) _The_
_[Journal of Pathology](http://paperpile.com/b/E1gbUN/RfYR)_ 256 (2): 214–22.
[Barretina, Jordi, Giordano Caponigro, Nicolas Stransky, Kavitha Venkatesan, Adam A. Margolin,](http://paperpile.com/b/E1gbUN/kDuBU)

[Sungjoon Kim, Christopher J. Wilson, et al. 2012. “The Cancer Cell Line Encyclopedia](http://paperpile.com/b/E1gbUN/kDuBU)
[Enables Predictive Modelling of Anticancer Drug Sensitivity.”](http://paperpile.com/b/E1gbUN/kDuBU) _Nature_ 483 (7391): 603–7.
[Beck, Christine R., José Luis Garcia-Perez, Richard M. Badge, and John V. Moran. 2011.](http://paperpile.com/b/E1gbUN/VW3mz)

[“LINE-1 Elements in Structural Variation and Disease.”](http://paperpile.com/b/E1gbUN/VW3mz) _Annual Review of Genomics and_
_[Human Genetics](http://paperpile.com/b/E1gbUN/VW3mz)_ 12:187–215.
[Bim, Larissa V., Fábio C. P. Navarro, Flávia O. F. Valente, José V. Lima-Junior, Rosana Delcelo,](http://paperpile.com/b/E1gbUN/PYNbh)

[Magnus R. Dias-da-Silva, Rui M. B. Maciel, Pedro A. F. Galante, and Janete M. Cerutti.](http://paperpile.com/b/E1gbUN/PYNbh)
[2019. “Retroposed Copies of RET Gene: A Somatically Acquired Event in Medullary](http://paperpile.com/b/E1gbUN/PYNbh)
Thyroid Carcinoma.” _[BMC Medical Genomics](http://paperpile.com/b/E1gbUN/PYNbh)_ 12 (1): 104.
[Bourque, Guillaume, Kathleen H. Burns, Mary Gehring, Vera Gorbunova, Andrei Seluanov,](http://paperpile.com/b/E1gbUN/t1vFC)

[Molly Hammell, Michaël Imbeault, et al. 2018. “Ten Things You Should Know about](http://paperpile.com/b/E1gbUN/t1vFC)
Transposable Elements.” _[Genome Biology](http://paperpile.com/b/E1gbUN/t1vFC)_ 19 (1): 199.
[Brady, Samuel W., Alexander M. Gout, and Jinghui Zhang. 2022. “Therapeutic and Prognostic](http://paperpile.com/b/E1gbUN/pfIO)

[Insights from the Analysis of Cancer Mutational Signatures.”](http://paperpile.com/b/E1gbUN/pfIO) _Trends in Genetics: TIG_ 38 (2):
[194–208.](http://paperpile.com/b/E1gbUN/pfIO)
[Brouha, Brook, Joshua Schustak, Richard M. Badge, Sheila Lutz-Prigge, Alexander H. Farley,](http://paperpile.com/b/E1gbUN/ShndP)

[John V. Moran, and Haig H. Kazazian Jr. 2003. “Hot L1s Account for the Bulk of](http://paperpile.com/b/E1gbUN/ShndP)
[Retrotransposition in the Human Population.”](http://paperpile.com/b/E1gbUN/ShndP) _Proceedings of the National Academy of_
_[Sciences of the United States of America](http://paperpile.com/b/E1gbUN/ShndP)_ 100 (9): 5280–85.
[Burns, Kathleen H. 2017. “Transposable Elements in Cancer.”](http://paperpile.com/b/E1gbUN/Fpqr) _Nature Reviews. Cancer_ 17 (7):

[415–24.](http://paperpile.com/b/E1gbUN/Fpqr)
[Carelli, Francesco Nicola, Takashi Hayakawa, Yasuhiro Go, Hiroo Imai, Maria Warnefors, and](http://paperpile.com/b/E1gbUN/3ir1Y)

[Henrik Kaessmann. 2016. “The Life History of Retrocopies Illuminates the Evolution of New](http://paperpile.com/b/E1gbUN/3ir1Y)
Mammalian Genes.” _[Genome Research](http://paperpile.com/b/E1gbUN/3ir1Y)_ 26 (3): 301–14.
[Casola, Claudio, and Esther Betrán. 2017. “The Genomic Impact of Gene Retrocopies: What](http://paperpile.com/b/E1gbUN/ZJJ1Q)

[Have We Learned from Comparative Genomics, Population Genomics, and Transcriptomic](http://paperpile.com/b/E1gbUN/ZJJ1Q)
Analyses?” _[Genome Biology and Evolution](http://paperpile.com/b/E1gbUN/ZJJ1Q)_ 9 (6): 1351–73.
[Chakravarty, Debyani, and David B. Solit. 2021. “Clinical Cancer Genomic Profiling.”](http://paperpile.com/b/E1gbUN/uFTf) _Nature_

_[Reviews. Genetics](http://paperpile.com/b/E1gbUN/uFTf)_ 22 (8): 483–501.
[Clark, Michael James, Nils Homer, Brian D. O’Connor, Zugen Chen, Ascia Eskin, Hane Lee,](http://paperpile.com/b/E1gbUN/pz52B)

[Barry Merriman, and Stanley F. Nelson. 2010. “U87MG Decoded: The Genomic Sequence](http://paperpile.com/b/E1gbUN/pz52B)

71

--- end of page=71 ---
## Página 73

[of a Cytogenetically Aberrant Human Cancer Cell Line.”](http://paperpile.com/b/E1gbUN/pz52B) _PLoS Genetics_ 6 (1): e1000832.
[Conceição, Helena B., Rafael L. V. Mercuri, Matheus P. M. de Castro, Daniel T. Ohara, Gabriela](http://paperpile.com/b/E1gbUN/JnRG)

[D. A. Guardia, and Pedro A. F. Galante. 2024. “RCPedia: A Global Resource for Studying](http://paperpile.com/b/E1gbUN/JnRG)
[and Exploring Retrocopies in Diverse Species.”](http://paperpile.com/b/E1gbUN/JnRG) _Bioinformatics_ 40 (9).
[https://doi.org/10.1093/bioinformatics/btae530.](http://paperpile.com/b/E1gbUN/JnRG)
[Connal, Siobhan, James M. Cameron, Alexandra Sala, Paul M. Brennan, David S. Palmer,](http://paperpile.com/b/E1gbUN/4LE4)

[Joshua D. Palmer, Haley Perlow, and Matthew J. Baker. 2023. “Liquid Biopsies: The Future](http://paperpile.com/b/E1gbUN/4LE4)
of Cancer Early Detection.” _[Journal of Translational Medicine](http://paperpile.com/b/E1gbUN/4LE4)_ 21 (1): 118.
[Cooke, Susanna L., Adam Shlien, John Marshall, Christodoulos P. Pipinikas, Inigo](http://paperpile.com/b/E1gbUN/x8wVH)

[Martincorena, Jose M. C. Tubio, Yilong Li, et al. 2014. “Processed Pseudogenes Acquired](http://paperpile.com/b/E1gbUN/x8wVH)
[Somatically during Cancer Development.”](http://paperpile.com/b/E1gbUN/x8wVH) _Nature Communications_ 5 (April):3644.
[Cortés-Ciriano, Isidro, Jake June-Koo Lee, Ruibin Xi, Dhawal Jain, Youngsook L. Jung, Lixing](http://paperpile.com/b/E1gbUN/ELw7)

[Yang, Dmitry Gordenin, et al. 2020. “Comprehensive Analysis of Chromothripsis in 2,658](http://paperpile.com/b/E1gbUN/ELw7)
[Human Cancers Using Whole-Genome Sequencing.”](http://paperpile.com/b/E1gbUN/ELw7) _Nature Genetics_ 52 (3): 331–41.
[Dang, Chi V. 2012. “MYC on the Path to Cancer.”](http://paperpile.com/b/E1gbUN/o2Wu) _Cell_ 149 (1): 22–35.
[Dayhoff, Margaret Oakley, and Robert S. Ledley. 1962. “Comprotein: A Computer Program to](http://paperpile.com/b/E1gbUN/3UfT)

[Aid Primary Protein Structure Determination.” In](http://paperpile.com/b/E1gbUN/3UfT) _Proceedings of the December 4-6, 1962,_
_Fall Joint Computer Conference_ [, 262–74. AFIPS ’62 (Fall). New York, NY, USA: Association](http://paperpile.com/b/E1gbUN/3UfT)
[for Computing Machinery.](http://paperpile.com/b/E1gbUN/3UfT)
[Doench, John G. 2018. “Am I Ready for CRISPR? A User’s Guide to Genetic Screens.”](http://paperpile.com/b/E1gbUN/BJ6US) _Nature_

_[Reviews. Genetics](http://paperpile.com/b/E1gbUN/BJ6US)_ 19 (2): 67–80.
[Ewing, Adam D., Tracy J. Ballinger, Dent Earl, Broad Institute Genome Sequencing and](http://paperpile.com/b/E1gbUN/Rd1HI)

[Analysis Program and Platform, Christopher C. Harris, Li Ding, Richard K. Wilson, and](http://paperpile.com/b/E1gbUN/Rd1HI)
[David Haussler. 2013. “Retrotransposition of Gene Transcripts Leads to Structural Variation](http://paperpile.com/b/E1gbUN/Rd1HI)
in Mammalian Genomes.” _[Genome Biology](http://paperpile.com/b/E1gbUN/Rd1HI)_ 14 (3): R22.
[Gardner, Eugene J., Vincent K. Lam, Daniel N. Harris, Nelson T. Chuang, Emma C. Scott, W.](http://paperpile.com/b/E1gbUN/aBOP)

[Stephen Pittard, Ryan E. Mills, 1000 Genomes Project Consortium, and Scott E. Devine.](http://paperpile.com/b/E1gbUN/aBOP)
[2017. “The Mobile Element Locator Tool (MELT): Population-Scale Mobile Element](http://paperpile.com/b/E1gbUN/aBOP)
Discovery and Biology.” _[Genome Research](http://paperpile.com/b/E1gbUN/aBOP)_ 27 (11): 1916–29.
[Garnett, Mathew J., Elena J. Edelman, Sonja J. Heidorn, Chris D. Greenman, Anahita Dastur,](http://paperpile.com/b/E1gbUN/DsJrW)

[King Wai Lau, Patricia Greninger, et al. 2012. “Systematic Identification of Genomic](http://paperpile.com/b/E1gbUN/DsJrW)
[Markers of Drug Sensitivity in Cancer Cells.”](http://paperpile.com/b/E1gbUN/DsJrW) _Nature_ 483 (7391): 570–75.
[Gauthier, Jeff, Antony T. Vincent, Steve J. Charette, and Nicolas Derome. 2019. “A Brief History](http://paperpile.com/b/E1gbUN/wZ4i)

of Bioinformatics.” _[Briefings in Bioinformatics](http://paperpile.com/b/E1gbUN/wZ4i)_ 20 (6): 1981–96.
[Gazdar, Adi F., Boning Gao, and John D. Minna. 2010. “Lung Cancer Cell Lines: Useless](http://paperpile.com/b/E1gbUN/01BZz)

[Artifacts or Invaluable Tools for Medical Science?”](http://paperpile.com/b/E1gbUN/01BZz) _Lung Cancer_ 68 (3): 309–18.
[Gazdar, Adi F., Luc Girard, William W. Lockwood, Wan L. Lam, and John D. Minna. 2010. “Lung](http://paperpile.com/b/E1gbUN/bIWxn)

[Cancer Cell Lines as Tools for Biomedical Discovery and Research.”](http://paperpile.com/b/E1gbUN/bIWxn) _Journal of the National_
_Cancer Institute_ [102 (17): 1310–21.](http://paperpile.com/b/E1gbUN/bIWxn)
[Ge, Steven Xijin, Dongmin Jung, and Runan Yao. 2020. “ShinyGO: A Graphical Gene-Set](http://paperpile.com/b/E1gbUN/5IvZ)

[Enrichment Tool for Animals and Plants.”](http://paperpile.com/b/E1gbUN/5IvZ) _Bioinformatics_ 36 (8): 2628–29.
[Ghandi, Mahmoud, Franklin W. Huang, Judit Jané-Valbuena, Gregory V. Kryukov, Christopher](http://paperpile.com/b/E1gbUN/Fkp3I)

[C. Lo, E. Robert McDonald 3rd, Jordi Barretina, et al. 2019. “Next-Generation](http://paperpile.com/b/E1gbUN/Fkp3I)
[Characterization of the Cancer Cell Line Encyclopedia.”](http://paperpile.com/b/E1gbUN/Fkp3I) _Nature_ 569 (7757): 503–8.
[Govindan, Ramaswamy, Li Ding, Malachi Griffith, Janakiraman Subramanian, Nathan D. Dees,](http://paperpile.com/b/E1gbUN/eMTB)

[Krishna L. Kanchi, Christopher A. Maher, et al. 2012. “Genomic Landscape of Non-Small](http://paperpile.com/b/E1gbUN/eMTB)
[Cell Lung Cancer in Smokers and Never-Smokers.”](http://paperpile.com/b/E1gbUN/eMTB) _Cell_ 150 (6): 1121–34.
[Hall, J. L., L. Dudley, P. R. Dobner, S. A. Lewis, and N. J. Cowan. 1983. “Identification of Two](http://paperpile.com/b/E1gbUN/pfiUw)

Human Beta-Tubulin Isotypes.” _[Molecular and Cellular Biology](http://paperpile.com/b/E1gbUN/pfiUw)_ 3 (5): 854–62.
[Hanahan, Douglas, and Robert A. Weinberg. 2011. “Hallmarks of Cancer: The next Generation.”](http://paperpile.com/b/E1gbUN/uTEg)

_Cell_ [144 (5): 646–74.](http://paperpile.com/b/E1gbUN/uTEg)

72

--- end of page=72 ---
## Página 74

[Hanahan, D., and R. A. Weinberg. 2000. “The Hallmarks of Cancer.”](http://paperpile.com/b/E1gbUN/y8sE) _Cell_ 100 (1): 57–70.
[“Human Genome Project Timeline.” 2019. Genome.gov. NHGRI. March 13, 2019.](http://paperpile.com/b/E1gbUN/C4Wj)

[https://www.genome.gov/human-genome-project/timeline.](https://www.genome.gov/human-genome-project/timeline)
[“Human [ Homo Sapiens ] Genomic Dataset.” n.d. Accessed February 7, 2024.](http://paperpile.com/b/E1gbUN/jhg6c)

[https://www.repeatmasker.org/species/hg.html.](https://www.repeatmasker.org/species/hg.html)
[International Human Genome Sequencing Consortium. 2004. “Finishing the Euchromatic](http://paperpile.com/b/E1gbUN/jVoz)

[Sequence of the Human Genome.”](http://paperpile.com/b/E1gbUN/jVoz) _Nature_ 431 (7011): 931–45.
[Jethwa, Ashok R., and Samir S. Khariwala. 2017. “Tobacco-Related Carcinogenesis in Head](http://paperpile.com/b/E1gbUN/k2VL)

and Neck Cancer.” _[Cancer Metastasis Reviews](http://paperpile.com/b/E1gbUN/k2VL)_ 36 (3): 411–23.
[Kaessmann, Henrik, Nicolas Vinckenbosch, and Manyuan Long. 2009. “RNA-Based Gene](http://paperpile.com/b/E1gbUN/Yypfi)

[Duplication: Mechanistic and Evolutionary Insights.”](http://paperpile.com/b/E1gbUN/Yypfi) _Nature Reviews. Genetics_ 10 (1):
[19–31.](http://paperpile.com/b/E1gbUN/Yypfi)
[Karreth, Florian A., Markus Reschke, Anna Ruocco, Christopher Ng, Bjoern Chapuy, Valentine](http://paperpile.com/b/E1gbUN/otvdw)

[Léopold, Marcela Sjoberg, et al. 2015. “The BRAF Pseudogene Functions as a Competitive](http://paperpile.com/b/E1gbUN/otvdw)
[Endogenous RNA and Induces Lymphoma in Vivo.”](http://paperpile.com/b/E1gbUN/otvdw) _Cell_ 161 (2): 319–32.
[Keefer, Laurel A., James R. White, Derrick E. Wood, Kelly M. R. Gerding, Kenneth C.](http://paperpile.com/b/E1gbUN/kYHh)

[Valkenburg, David Riley, Christopher Gault, et al. 2022. “Automated next-Generation](http://paperpile.com/b/E1gbUN/kYHh)
[Profiling of Genomic Alterations in Human Cancers.”](http://paperpile.com/b/E1gbUN/kYHh) _Nature Communications_ 13 (1): 2830.
[Koning, A. P. Jason de, Wanjun Gu, Todd A. Castoe, Mark A. Batzer, and David D. Pollock.](http://paperpile.com/b/E1gbUN/758Fq)

[2011. “Repetitive Elements May Comprise over Two-Thirds of the Human Genome.”](http://paperpile.com/b/E1gbUN/758Fq) _PLoS_
_Genetics_ [7 (12): e1002384.](http://paperpile.com/b/E1gbUN/758Fq)
[Korbel, Jan O., and Peter J. Campbell. 2013. “Criteria for Inference of Chromothripsis in Cancer](http://paperpile.com/b/E1gbUN/dgh9)

Genomes.” _Cell_ [152 (6): 1226–36.](http://paperpile.com/b/E1gbUN/dgh9)
[Kosti, Adam, Jennifer Chiou, Gabriela D. A. Guardia, Xiufen Lei, Henriette Balinda, Tesha](http://paperpile.com/b/E1gbUN/tq4H)

[Landry, Xiyuan Lu, et al. 2023. “ELF4 Is a Critical Component of a miRNA-Transcription](http://paperpile.com/b/E1gbUN/tq4H)
[Factor Network and Is a Bridge Regulator of Glioblastoma Receptor Signaling and Lipid](http://paperpile.com/b/E1gbUN/tq4H)
Dynamics.” _[Neuro-Oncology](http://paperpile.com/b/E1gbUN/tq4H)_ 25 (3): 459–70.
[Lander, Eric S., Lauren M. Linton, Bruce Birren, Chad Nusbaum, Michael C. Zody, Jennifer](http://paperpile.com/b/E1gbUN/w8BE)

[Baldwin, Keri Devon, et al. 2001. “Initial Sequencing and Analysis of the Human Genome.”](http://paperpile.com/b/E1gbUN/w8BE)
_Nature_ [409 (6822): 860–921.](http://paperpile.com/b/E1gbUN/w8BE)
[Li, Haoxin, Shaoyang Ning, Mahmoud Ghandi, Gregory V. Kryukov, Shuba Gopal, Amy Deik,](http://paperpile.com/b/E1gbUN/60Hb5)

[Amanda Souza, et al. 2019. “The Landscape of Cancer Cell Line Metabolism.”](http://paperpile.com/b/E1gbUN/60Hb5) _Nature_
_Medicine_ [25 (5): 850–60.](http://paperpile.com/b/E1gbUN/60Hb5)
[Li, Yilong, Nicola D. Roberts, Jeremiah A. Wala, Ofer Shapira, Steven E. Schumacher, Kiran](http://paperpile.com/b/E1gbUN/aE5j)

[Kumar, Ekta Khurana, et al. 2020. “Patterns of Somatic Structural Variation in Human](http://paperpile.com/b/E1gbUN/aE5j)
Cancer Genomes.” _[Nature](http://paperpile.com/b/E1gbUN/aE5j)_ 578 (7793): 112–21.
[Marcelino Meliso, Fabiana, Christopher G. Hubert, Pedro A. Favoretto Galante, and Luiz O.](http://paperpile.com/b/E1gbUN/QVpz)

[Penalva. 2017. “RNA Processing as an Alternative Route to Attack Glioblastoma.”](http://paperpile.com/b/E1gbUN/QVpz) _Human_
_Genetics_ [136 (9): 1129–41.](http://paperpile.com/b/E1gbUN/QVpz)
[Martínez-Jiménez, Francisco, Ferran Muiños, Inés Sentís, Jordi Deu-Pons, Iker Reyes-Salazar,](http://paperpile.com/b/E1gbUN/8k8h)

[Claudia Arnedo-Pac, Loris Mularoni, et al. 2020. “A Compendium of Mutational Cancer](http://paperpile.com/b/E1gbUN/8k8h)
Driver Genes.” _[Nature Reviews. Cancer](http://paperpile.com/b/E1gbUN/8k8h)_ 20 (10): 555–72.
[McCLINTOCK, B. 1950. “The Origin and Behavior of Mutable Loci in Maize.”](http://paperpile.com/b/E1gbUN/hdbt) _Proceedings of the_

_[National Academy of Sciences of the United States of America](http://paperpile.com/b/E1gbUN/hdbt)_ 36 (6): 344–55.
[McCombie, W. Richard, John D. McPherson, and Elaine R. Mardis. 2019. “Next-Generation](http://paperpile.com/b/E1gbUN/4mo7)

Sequencing Technologies.” _[Cold Spring Harbor Perspectives in Medicine](http://paperpile.com/b/E1gbUN/4mo7)_ 9 (11).
[https://doi.org/10.1101/cshperspect.a036798.](http://paperpile.com/b/E1gbUN/4mo7)
[Miller, Thiago L. A., Fernanda Orpinelli, José Leonel L. Buzzo, and Pedro A. F. Galante. 2020.](http://paperpile.com/b/E1gbUN/k0Roi)

[“sideRETRO: A Pipeline for Identifying Somatic and Polymorphic Insertions of Processed](http://paperpile.com/b/E1gbUN/k0Roi)
[Pseudogenes or Retrocopies.”](http://paperpile.com/b/E1gbUN/k0Roi) _Bioinformatics_, July.
[https://doi.org/10.1093/bioinformatics/btaa689.](http://paperpile.com/b/E1gbUN/k0Roi)

73

--- end of page=73 ---
## Página 75

[Muotri, Alysson R., Vi T. Chu, Maria C. N. Marchetto, Wei Deng, John V. Moran, and Fred H.](http://paperpile.com/b/E1gbUN/kG3d)

[Gage. 2005. “Somatic Mosaicism in Neuronal Precursor Cells Mediated by L1](http://paperpile.com/b/E1gbUN/kG3d)
Retrotransposition.” _[Nature](http://paperpile.com/b/E1gbUN/kG3d)_ 435 (7044): 903–10.
[Naslavsky, Michel S., Marilia O. Scliar, Guilherme L. Yamamoto, Jaqueline Yu Ting Wang,](http://paperpile.com/b/E1gbUN/hhL1)

[Stepanka Zverinova, Tatiana Karp, Kelly Nunes, et al. 2022. “Whole-Genome Sequencing](http://paperpile.com/b/E1gbUN/hhL1)
[of 1,171 Elderly Admixed Individuals from Brazil.”](http://paperpile.com/b/E1gbUN/hhL1) _Nature Communications_ 13 (1): 1–11.
[Navarro, Fábio C. P., and Pedro A. F. Galante. 2013. “RCPedia: A Database of Retrocopied](http://paperpile.com/b/E1gbUN/30Pnr)

Genes.” _[Bioinformatics](http://paperpile.com/b/E1gbUN/30Pnr)_ 29 (9): 1235–37.
[———. 2015. “A Genome-Wide Landscape of Retrocopies in Primate Genomes.”](http://paperpile.com/b/E1gbUN/OzO88) _Genome_

_[Biology and Evolution](http://paperpile.com/b/E1gbUN/OzO88)_ 7 (8): 2265–75.
[Neve, Richard M., Koei Chin, Jane Fridlyand, Jennifer Yeh, Frederick L. Baehner, Tea Fevr,](http://paperpile.com/b/E1gbUN/Nstt3)

[Laura Clark, et al. 2006. “A Collection of Breast Cancer Cell Lines for the Study of](http://paperpile.com/b/E1gbUN/Nstt3)
[Functionally Distinct Cancer Subtypes.”](http://paperpile.com/b/E1gbUN/Nstt3) _Cancer Cell_ 10 (6): 515–27.
Ohno, Susumu. 1970. _[Evolution by Gene Duplication](http://paperpile.com/b/E1gbUN/R2gR)_ . Berlin, Heidelberg: Springer Berlin

[Heidelberg.](http://paperpile.com/b/E1gbUN/R2gR)
[Oliver, Keith R., and Wayne K. Greene. 2009. “Transposable Elements: Powerful Facilitators of](http://paperpile.com/b/E1gbUN/tD4v)

Evolution.” _[BioEssays: News and Reviews in Molecular, Cellular and Developmental](http://paperpile.com/b/E1gbUN/tD4v)_
_Biology_ [31 (7): 703–14.](http://paperpile.com/b/E1gbUN/tD4v)
[Paluch-Shimon, S., F. Cardoso, C. Sessa, J. Balmana, M. J. Cardoso, F. Gilbert, E. Senkus, and](http://paperpile.com/b/E1gbUN/gs4j)

[ESMO Guidelines Committee. 2016. “Prevention and Screening in BRCA Mutation Carriers](http://paperpile.com/b/E1gbUN/gs4j)
[and Other Breast/ovarian Hereditary Cancer Syndromes: ESMO Clinical Practice](http://paperpile.com/b/E1gbUN/gs4j)
[Guidelines for Cancer Prevention and Screening.”](http://paperpile.com/b/E1gbUN/gs4j) _Annals of Oncology: Official Journal of_
_[the European Society for Medical Oncology / ESMO](http://paperpile.com/b/E1gbUN/gs4j)_ 27 (suppl 5): v103–10.
[Poliseno, Laura, Leonardo Salmena, Jiangwen Zhang, Brett Carver, William J. Haveman, and](http://paperpile.com/b/E1gbUN/dRTXt)

[Pier Paolo Pandolfi. 2010. “A Coding-Independent Function of Gene and Pseudogene](http://paperpile.com/b/E1gbUN/dRTXt)
[mRNAs Regulates Tumour Biology.”](http://paperpile.com/b/E1gbUN/dRTXt) _Nature_ 465 (7301): 1033–38.
[Quigley, David A., Ha X. Dang, Shuang G. Zhao, Paul Lloyd, Rahul Aggarwal, Joshi J. Alumkal,](http://paperpile.com/b/E1gbUN/dfJd)

[Adam Foye, et al. 2018. “Genomic Hallmarks and Structural Variation in Metastatic Prostate](http://paperpile.com/b/E1gbUN/dfJd)
Cancer.” _Cell_ [174 (3): 758–69.e9.](http://paperpile.com/b/E1gbUN/dfJd)
[Robinson, James T., Helga Thorvaldsdóttir, Wendy Winckler, Mitchell Guttman, Eric S. Lander,](http://paperpile.com/b/E1gbUN/1mMm)

[Gad Getz, and Jill P. Mesirov. 2011. “Integrative Genomics Viewer.”](http://paperpile.com/b/E1gbUN/1mMm) _Nature Biotechnology_
[29 (1): 24–26.](http://paperpile.com/b/E1gbUN/1mMm)
[Rodriguez-Martin, Bernardo, Eva G. Alvarez, Adrian Baez-Ortega, Jorge Zamora, Fran Supek,](http://paperpile.com/b/E1gbUN/vzQPB)

[Jonas Demeulemeester, Martin Santamarina, et al. 2020. “Pan-Cancer Analysis of Whole](http://paperpile.com/b/E1gbUN/vzQPB)
[Genomes Identifies Driver Rearrangements Promoted by LINE-1 Retrotransposition.”](http://paperpile.com/b/E1gbUN/vzQPB)
_[Nature Genetics](http://paperpile.com/b/E1gbUN/vzQPB)_ 52 (3): 306–19.
[———. 2023. “Author Correction: Pan-Cancer Analysis of Whole Genomes Identifies Driver](http://paperpile.com/b/E1gbUN/Phb7)

[Rearrangements Promoted by LINE-1 Retrotransposition.”](http://paperpile.com/b/E1gbUN/Phb7) _Nature Genetics_ 55 (6): 1080.
[Salmena, Leonardo, Laura Poliseno, Yvonne Tay, Lev Kats, and Pier Paolo Pandolfi. 2011. “A](http://paperpile.com/b/E1gbUN/DJoZy)

[ceRNA Hypothesis: The Rosetta Stone of a Hidden RNA Language?”](http://paperpile.com/b/E1gbUN/DJoZy) _Cell_ 146 (3): 353–58.
[Scherer, W. F., J. T. Syverton, and G. O. Gey. 1953. “Studies on the Propagation in Vitro of](http://paperpile.com/b/E1gbUN/UyaYQ)

[Poliomyelitis Viruses: IV. Viral Multiplication in a Stable Strain of Human Malignant](http://paperpile.com/b/E1gbUN/UyaYQ)
[Epithelial Cells (strain HeLa) Derived from an ....”](http://paperpile.com/b/E1gbUN/UyaYQ) _The Journal of Experimental_ .
[https://rupress.org/jem/article-abstract/97/5/695/10711.](https://rupress.org/jem/article-abstract/97/5/695/10711)
[Schrider, Daniel R., Fabio C. P. Navarro, Pedro A. F. Galante, Raphael B. Parmigiani, Anamaria](http://paperpile.com/b/E1gbUN/k1mUA)

[A. Camargo, Matthew W. Hahn, and Sandro J. de Souza. 2013. “Gene Copy-Number](http://paperpile.com/b/E1gbUN/k1mUA)
[Polymorphism Caused by Retrotransposition in Humans.”](http://paperpile.com/b/E1gbUN/k1mUA) _PLoS Genetics_ 9 (1): e1003242.
[Shashidharan, Pullanipally, and Andreas Plaitakis. 2014. “The Discovery of Human of GLUD2](http://paperpile.com/b/E1gbUN/XIm3V)

[Glutamate Dehydrogenase and Its Implications for Cell Function in Health and Disease.”](http://paperpile.com/b/E1gbUN/XIm3V)
_[Neurochemical Research](http://paperpile.com/b/E1gbUN/XIm3V)_ 39 (3): 460–70.
[Shendure, Jay, and Joshua M. Akey. 2015. “The Origins, Determinants, and Consequences of](http://paperpile.com/b/E1gbUN/OaX8)

74

--- end of page=74 ---
## Página 76

Human Mutations.” _[Science](http://paperpile.com/b/E1gbUN/OaX8)_ 349 (6255): 1478–83.
[Shoemaker, Robert H. 2006. “The NCI60 Human Tumour Cell Line Anticancer Drug Screen.”](http://paperpile.com/b/E1gbUN/s5kAM)

_[Nature Reviews. Cancer](http://paperpile.com/b/E1gbUN/s5kAM)_ 6 (10): 813–23.
[Sinkala, Musalula. 2023. “Mutational Landscape of Cancer-Driver Genes across Human](http://paperpile.com/b/E1gbUN/5ECw)

Cancers.” _[Scientific Reports](http://paperpile.com/b/E1gbUN/5ECw)_ 13 (1): 12742.
[Slatko, Barton E., Andrew F. Gardner, and Frederick M. Ausubel. 2018. “Overview of](http://paperpile.com/b/E1gbUN/uSa2)

Next-Generation Sequencing Technologies.” _[Current Protocols in Molecular Biology / Edited](http://paperpile.com/b/E1gbUN/uSa2)_
_[by Frederick M. Ausubel ... [et Al.]](http://paperpile.com/b/E1gbUN/uSa2)_ 122 (1): e59.
[Soneson, Charlotte, Michael I. Love, and Mark D. Robinson. 2015. “Differential Analyses for](http://paperpile.com/b/E1gbUN/TAF5)

[RNA-Seq: Transcript-Level Estimates Improve Gene-Level Inferences.”](http://paperpile.com/b/E1gbUN/TAF5) _F1000Research_ 4
[(December):1521.](http://paperpile.com/b/E1gbUN/TAF5)
[Staszak, Klaudia, and Izabela Makałowska. 2021. “Cancer, Retrogenes, and Evolution.”](http://paperpile.com/b/E1gbUN/lWsKf) _Life_ 11

[(1). https://doi.org/10.3390/life11010072.](http://paperpile.com/b/E1gbUN/lWsKf)
[Sun, Yi-Sheng, Zhao Zhao, Zhang-Nv Yang, Fang Xu, Hang-Jing Lu, Zhi-Yong Zhu, Wen Shi,](http://paperpile.com/b/E1gbUN/2bmY)

[Jianmin Jiang, Ping-Ping Yao, and Han-Ping Zhu. 2017. “Risk Factors and Preventions of](http://paperpile.com/b/E1gbUN/2bmY)
Breast Cancer.” _[International Journal of Biological Sciences](http://paperpile.com/b/E1gbUN/2bmY)_ 13 (11): 1387–97.
[Supek, Fran, Matko Bošnjak, Nives Škunca, and Tomislav Šmuc. 2011. “REVIGO Summarizes](http://paperpile.com/b/E1gbUN/mSGM)

[and Visualizes Long Lists of Gene Ontology Terms.”](http://paperpile.com/b/E1gbUN/mSGM) _PloS One_ 6 (7): e21800.
[Suriano, Gianpaolo, Nikoleta Vrcelj, Janine Senz, Paulo Ferreira, Hamid Masoudi, Kelley Cox,](http://paperpile.com/b/E1gbUN/J196)

[Sergio Nabais, et al. 2005. “Beta-Catenin (CTNNB1) Gene Amplification: A New](http://paperpile.com/b/E1gbUN/J196)
[Mechanism of Protein Overexpression in Cancer.”](http://paperpile.com/b/E1gbUN/J196) _Genes, Chromosomes & Cancer_ 42 (3):
[238–46.](http://paperpile.com/b/E1gbUN/J196)
[Takahashi, N., S. Ueda, M. Obata, T. Nikaido, S. Nakai, and T. Honjo. 1982. “Structure of](http://paperpile.com/b/E1gbUN/54nfC)

[Human Immunoglobulin Gamma Genes: Implications for Evolution of a Gene Family.”](http://paperpile.com/b/E1gbUN/54nfC) _Cell_
[29 (2): 671–79.](http://paperpile.com/b/E1gbUN/54nfC)
[The. 2023. “How the Human Genome Project Revolutionised Biology.”](http://paperpile.com/b/E1gbUN/oX1b) _The Economist_, April 8,

[2023.](http://paperpile.com/b/E1gbUN/oX1b)
[https://www.economist.com/science-and-technology/2023/04/08/how-the-human-genome-p](https://www.economist.com/science-and-technology/2023/04/08/how-the-human-genome-project-revolutionised-biology)
[roject-revolutionised-biology.](https://www.economist.com/science-and-technology/2023/04/08/how-the-human-genome-project-revolutionised-biology)
[Tomczak, Katarzyna, Patrycja Czerwińska, and Maciej Wiznerowicz. 2015. “The Cancer](http://paperpile.com/b/E1gbUN/fVbh)

[Genome Atlas (TCGA): An Immeasurable Source of Knowledge.”](http://paperpile.com/b/E1gbUN/fVbh) _Contemporary Oncology_
_(Poznan, Poland)_ [19 (1A): A68–77.](http://paperpile.com/b/E1gbUN/fVbh)
[Tsimberidou, Apostolia M., Elena Fountzilas, Mina Nikanjam, and Razelle Kurzrock. 2020.](http://paperpile.com/b/E1gbUN/uY8p)

[“Review of Precision Cancer Medicine: Evolution of the Treatment Paradigm.”](http://paperpile.com/b/E1gbUN/uY8p) _Cancer_
_Treatment Reviews_ [86 (102019): 102019.](http://paperpile.com/b/E1gbUN/uY8p)
[“UCSC Genome Browser Home.” n.d. Accessed October 1, 2024. https://genome.ucsc.edu/.](http://paperpile.com/b/E1gbUN/zJV5)
[Vanin, E. F. 1985. “Processed Pseudogenes: Characteristics and Evolution.”](http://paperpile.com/b/E1gbUN/vh7kh) _Annual Review of_

_Genetics_ [19:253–72.](http://paperpile.com/b/E1gbUN/vh7kh)
[Wells, Jonathan N., and Cédric Feschotte. 2020. “A Field Guide to Eukaryotic Transposable](http://paperpile.com/b/E1gbUN/PiTKP)

Elements.” _[Annual Review of Genetics](http://paperpile.com/b/E1gbUN/PiTKP)_ 54 (November):539–61.
“World Health Organization (WHO).” 2005. In _[Yearbook of the United Nations 2005](http://paperpile.com/b/E1gbUN/bKO8)_, 1572–73.

[UN.](http://paperpile.com/b/E1gbUN/bKO8)
[Yang, Lixing, Lovelace J. Luquette, Nils Gehlenborg, Ruibin Xi, Psalm S. Haseley, Chih-Heng](http://paperpile.com/b/E1gbUN/xlrv)

[Hsieh, Chengsheng Zhang, et al. 2013. “Diverse Mechanisms of Somatic Structural](http://paperpile.com/b/E1gbUN/xlrv)
[Variations in Human Cancer Genomes.”](http://paperpile.com/b/E1gbUN/xlrv) _Cell_ 153 (4): 919–29.
[Zhao, Qi, Otavia L. Caballero, Samuel Levy, Brian J. Stevenson, Christian Iseli, Sandro J. de](http://paperpile.com/b/E1gbUN/ONzUx)

[Souza, Pedro A. Galante, et al. 2009. “Transcriptome-Guided Characterization of Genomic](http://paperpile.com/b/E1gbUN/ONzUx)
[Rearrangements in a Breast Cancer Cell Line.”](http://paperpile.com/b/E1gbUN/ONzUx) _Proceedings of the National Academy of_
_[Sciences of the United States of America](http://paperpile.com/b/E1gbUN/ONzUx)_ 106 (6): 1886–91.
[Zody, Michael C., Manuel Garber, David J. Adams, Ted Sharpe, Jennifer Harrow, James R.](http://paperpile.com/b/E1gbUN/dOTY)

[Lupski, Christine Nicholson, et al. 2006. “DNA Sequence of Human Chromosome 17 and](http://paperpile.com/b/E1gbUN/dOTY)

75

--- end of page=75 ---
## Página 77

[Analysis of Rearrangement in the Human Lineage.”](http://paperpile.com/b/E1gbUN/dOTY) _Nature_ 440 (7087): 1045–49.

76

--- end of page=76 ---
## Página 78

## APÊNDICES

**Script de download de dados pelo SRA - source_download_SRA.sh**

```
#O download de arquivos de RNA-Seq pode necessitar de adaptação do índice
de colunas
#Para cada linha do arquivo manifest do SRA
cat manifest-SRA.txt | head -n25 | while read line; do

#Guardar variáveis de identificação do arquivo
sample=$(echo $line | awk '{print $14}');

url_1=$(echo $line | awk '{print $13}' | awk -F";" '{print$1}');
url_2=$(echo $line | awk '{print $13}' | awk -F";" '{print$2}');

md5_1=$(echo $line | awk '{print $12}' | awk -F";" '{print$1}');
md5_2=$(echo $line | awk '{print $12}' | awk -F";" '{print$2}');

file_1=$(echo $url_1 | awk -F"/" '{print $7}');
file_2=$(echo $url_2 | awk -F"/" '{print $7}');

#Baixar arquivos
echo $url_1;
echo $url_2;
wget ftp://$url_1;
wget ftp://$url_2;

#Calcular o md5 sum para cada arquivo baixado
md5check_1=$(md5sum $file_1 | cut -d ' ' -f1);
md5check_2=$(md5sum $file_2 | cut -d ' ' -f1);

#Checar o md5 sum
if [[ "$md5_1" == "$md5check_1" && "$md5_2" == "$md5check_2" ]]; then

#Renomear arquivo
mv $file_1 $sample'_R1.fastq.gz'
mv $file_2 $sample'_R2.fastq.gz'

#Escrever no log
echo $sample ' SUCCESS' >> log_processing.txt;

else

echo $sample ' ERROR' >> log_processing.txt;

fi

done

```

77

--- end of page=77 ---
## Página 79

**Script de alinhamento de Fastq pelo BWA mem - source_alignment.sh**

```
# Alinhamento de arquivos fastq.gz de Whole Genome Sequencing

n_processadores=16

# Alinhamnto de arquivos utilizando o bwa mem
for file in $(ls *R1.fastq.gz); do

#Usar o nome da amostra. Desconsidera os ultimos e caracteres e o '_'
sample=$(echo $file | sed 's/.\///' | sed 's/_R1.fastq.gz//');

# Alinhar com bwa mem, transformando em BAM
# Utilizar o genoma de referência indexado para o BWA
bwa mem -t $n_processadores toBWA.25chrs/hg38.25chr.fa

$sample'_R1.fastq.gz' $sample'_R2.fastq.gz' 2>log_mapped_$sample.bam |

samtools view -h -b > mapped_$sample.bam

done

```

78

--- end of page=78 ---
## Página 80

**Script para rodar o sideRETRO para arquivos BAM de genoma -**
**source_retrocnvcalling.sh**

```
n_processadores=12

# Anotações do genoma de referência: link_gencode.v36.annotation.gtf
# Genoma de referência: link_hg38.25chr.fa

# Para todos os arquivos bam da pasta atual
for file in `find . -name "*.bam"`; do

#Pegar o nome da amostra
sample=$(echo $file | sed 's/.\///' | sed 's/.bam//');

#Rodar as etapas consecutivas do sideRETRO
sider process-sample $sample.bam -a link_gencode.v36.annotation.gtf -p
ps_$sample -t $n_processadores -l ps_log_$sample.log

sider merge-call ps_$sample.db -m 5 -t $n_processadores -p mc_$sample
-l mc_log_$sample.log

sider make-vcf mc_$sample.db -r link_hg38.25chr.fa -p mv_$sample -l
mv_log_$sample.log

done

```

79

--- end of page=79 ---
## Página 81

**Script para quantificação de expressão utilizando o Kallisto - source_kallisto.sh**

```
#Criar o index do Kallisto para seu genoma de referência
kallisto index -i geneSeq_v38.idx gencode.v38.transcripts.fa.gz

#Para todos os arquivos fastq de RNA-Seq:
for file in `find . -name "*1.fastq.gz"`; do

#Pegar nome da amostra
sample=$(basename $file | sed 's/_R1.fastq.gz//');

#Rodar o kallisto
kallisto quant -i geneSeq_v38.idx -o output_${sample} -t 13 $file
$sample'_R2.fastq.gz' ;

done

#Parameters:

#Nome do index do kallisto (-i)
#Diretório para o output (-o)
#Número de threads (-t; default: 1)

```

80

--- end of page=80 ---
## Página 82

**Script para agregação da expressão por gene, utilizando o TXimport - source_tximport.R**

```
#Carregar bibliotecas
library("tximport")
library("readr")

#Pegar outputs do kalisto para processamento, na pasta 1_kallisto
files = list.files(path="../1_kallisto/",pattern="abundance.h5",
recursive=T, full.names=T)
samples = gsub("/abundance.h5","",gsub("../1_kallisto//output_", "",
files))
names(files) = samples

#Pegar mapping transcrito x gene (necessário a partir de uma anotação)
tx2gene = read_csv("txgene.csv",col_names=T)

#Importar arquivos
txi.kallisto = tximport(files, type="kallisto", tx2gene=tx2gene,
countsFromAbundance="lengthScaledTPM")

#Extrair contagem por gene (arredondada) e valores de TPM
counts = round(txi.kallisto$counts)
tpm = txi.kallisto$abundance

#Remover genes PAR_Y
counts = counts[grep("PAR_Y",rownames(counts),invert=T),]
tpm = tpm[grep("PAR_Y",rownames(tpm),invert=T),]

#Escrever resultado em arquivos
tissue <- tolower(gsub("/abundance.h5", "",
gsub("../1_kallisto//output_[^_]*_","", as.character(files[1]))))
write.table(counts, paste(tissue, "count.txt", sep="_"),row.names=T,
col.names=T, quote=F, sep="\t")
write.table(tpm,paste(tissue, "tpm.txt", sep="_"),row.names=T,
col.names=T, quote=F, sep="\t")

```

81

--- end of page=81 ---
