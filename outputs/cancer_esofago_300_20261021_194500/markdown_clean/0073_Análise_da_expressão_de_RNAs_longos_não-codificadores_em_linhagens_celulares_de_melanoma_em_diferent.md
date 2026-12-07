# 0073_Análise_da_expressão_de_RNAs_longos_não-codificadores_em_linhagens_celulares_de_melanoma_em_diferent

## Página 1
# **UNIVERSIDADE DE SÃO PAULO** **FACULDADE DE MEDICINA DE RIBEIRÃO PRETO** **PROGRAMA DE PÓS-GRADUAÇÃO EM GENÉTICA** **ÁDAMO DAVI DIÓGENES SIENA** **Análise da expressão de RNAs longos não-codificadores** **em linhagens celulares de melanoma em diferentes** **estágios de progressão tumoral** **RIBEIRÃO PRETO** **2016**

--- end of page=0 ---
## Página 2
**ÁDAMO DAVI DIÓGENES SIENA**

## **Análise da expressão de rnas longos não-codificadores em** **linhagens celulares de melanoma em diferentes estágios de** **progressão tumoral**

Dissertação de Mestrado apresentada à
Faculdade de Medicina de Ribeirão Preto da
Universidade de São Paulo, para obtenção do
título de Mestre em Ciências.

Área de Concentração: Genética

Orientador: Prof. Dr. Wilson Araújo da Silva Jr

RIBEIRÃO PRETO

--- end of page=1 ---
## Página 3
Autorizo a reprodução e divulgação total ou parcial deste trabalho, por qualquer meio
convencional ou eletrônico, para fins de estudo e pesquisa, desde que citada a fonte.

**FICHA CATALOGRÁFICA**

_Siena, Ádamo Davi Diógenes_

Análise da Expressão de RNAs Longos Não-Codificadores em Linhagens Celulares

de Melanoma em Diferentes Estágios de Progressão Tumoral. Ribeirão Preto, 2016.

/ Ádamo Davi Diógenes Siena; Orientador. Wilson Araujo da Silva Jr. – Ribeirão

Preto, 2016.

111 f.:il; 30 cm

Dissertação de Mestrado apresentada à Faculdade de Medicina de Ribeirão
Preto/USPo, Área de concentração: Genética; Orientador: Araujo da Silva Jr.,
Wilson.para obtenção do título de Mestre em Ciências.

1. Melanoma. 2. Long noncoding RNA. 3. Progressão tumoral. 4. RNA-seq.

5. Câncer

--- end of page=2 ---
## Página 4
**FOLHA DE APROVAÇÃO**

Nome: Siena, Ádamo Davi Diógenes

TITULO: Análise da Expressão de RNAs Longos Não-Codificadores em Linhagens
Celulares de Melanoma em Diferentes Estágios de Progressão Tumoral.

Dissertação de Mestrado apresentada à
Faculdade de Medicina de Ribeirão Preto,
Universidade de São Paulo, para obtenção do
título de mestre em Ciências.

Área de Concentração: Genética

Aprovado em: ____/____/________

**Banca Examinadora**

Prof.Dr__________________________Instituição:__________________________

Julgamento:______________________Assinatura:__________________________

Prof. Dr__________________________Instituição:__________________________

Julgamento:______________________Assinatura:__________________________

Prof. Dr__________________________Instituição:__________________________

Julgamento:______________________Assinatura:__________________________

--- end of page=3 ---
## Página 5
**APOIO E SUPORTE FINANCEIRO**

Este trabalho bem como a sua apresentação em diversos congressos foi realizado
com o apoio financeiro das seguintes instituições e entidades:

 Fundação de Amparo à Pesquisa do Estado de São Paulo – FAPESP.
 Conselho Nacional de Desenvolvimento Científico e Tecnológico – CNPq.
 Coordenação de Aperfeiçoamento de Pessoal de Nível Superior – CAPES.
 Fundação de Apoio ao Ensino, Pesquisa e Assistência – FAEPA.
 Faculdade de Medicina de Ribeirão Preto – FMRP/USP.
 Fundação Hemocentro de Ribeirão Preto.

--- end of page=4 ---
## Página 6
# **DEDICO** À minha mãe, Benedita Inacio ( in memoriam ), por sua humildade, amor e apoio incondicionais às minhas escolhas. Sentirei saudades de uma das minhas maiores dificuldades: a tentativa continua de lhe fazer entender o que era Genética (ou o que se estuda em Biologia). E como no fim bastava tão bem minha empolgação e brilho nos olhos. Você deixou saudades.

--- end of page=5 ---
## Página 7
# **_Vidole vitano,_** **_Kipi bora_**

## “cinco dedos, qual o melhor?” **Provérbio africano**

--- end of page=6 ---
## Página 8
**AGRADECIMENTOS**

Ao Prof. Dr. Wilson Araujo Silva Jr., pela oportunidade de participar do grupo de

pesquisa, pela orientação e contribuição para meu crescimento cientifico e

profissional.

Aos colegas do Laborátorio de Genética Molecular e Bioinformática (LGMB), em

especial à Adriana, Andrés, Anelisa, Anemari, Bruna, Daniele, Diana, Isabela,

Jessica, Kamila, Luiza, Simone e Thais, pelo saudável e prazeroso ambiente de

trabalho, cotidiano de aprendizado e pela amizade.

A Dra. Greice Molfetta, por sua paciencia, amizade, ensinamentos e auxilio na

solução dos problemas inerentes do cotidiano laboratorial.

À Cibele Cardoso, do Laboratório de Biologia Celular e Molecular do Câncer, pela

sua disponibilidade e auxilio com as linhagens celulares quando solicitada.

Ao meu pai, Antonio Carlos Siena, por seu apoio durante toda minha vida e carreira

profissional, por sempre me ensinar aquilo que a Academia não tem como objetivo

e por sempre me lembrar de minhas raizes.

Ao meu irmão e sua esposa, Isaiais Inacio Siena e Kelly Michelin Siena, por sempre

me incentivarem a lutar pelos meus sonhos e por seu apoio em todos os momentos

cruciais deste processo. Também aos meus sobrinhos, Fernandinho e Karoline, por

sua admiração e respeito.

Aos amigos, em especial ao Bill, Daniel, David, Fábio e Henrique, pela parceria nos

momentos de diversão e apoio nos momentos dificeis, tornando a caminhada mais

leve e prazerosa.

A parceira de todos os momentos, Thais Coelho, por sua companhia em todos os

momentos importantes, seu carinho, atenção e ajuda nos momentos difíceis.

Ao Conselho Nacional de Desenvolvimento Científico e Tecnológico – CNPq, pela

concessão de bolsa de mestrado e pelo apoio financeiro para desenvolvimento desta

pesquisa.

--- end of page=7 ---
## Página 9
À Fundação de Amparo à Pesquisa do Estado de São Paulo - FAPESP, pelo suporte

estrutural, logistico, admnistrativo e financeiro provido via CEPID, fundamental para

a realização desta pesquisa.

À Fundação Hemocentro de Ribeirão Preto, pelo suporte estrutural, admnistrativo e

logistico, fundamental para a realização desta pesquisa.

À Fundação de Apoio Ao Ensino, Pesquisa e Assistência do HCFMRP-USP

(FAEPA), pelo suporte financeiro para realização de atividades academicas.

--- end of page=8 ---
## Página 10
**RESUMO**

Siena, A. D. D. **Análise da Expressão de RNAs Longos Não-Codificadores em**

**Linhagens Celulares de Melanoma em Diferentes Estágios de Progressão**

**Tumoral.** 2016. 111 f. Dissertação (Mestrado) - Faculdade de Medicina,

Universidade de São Paulo, Ribeirão Preto, 2016.

Evidências sugerem que somente cerca de 2% do genoma codifica proteínas,

mas que a maior parte dos 80% restante possui atividade transcricional. Por não ser

codificadora de proteínas, essa fração do genoma foi considerada como 'DNA lixo'.

Entretanto, estudos mais recentes e análises pós-ENCODE vem demonstrando que

parte significativa destes RNAs não-codificantes desempenham papéis importantes

em processos biológicos essenciais e também em doenças. Os RNAs longos não

codificadores (lncRNAs) embora tradicionalmente conhecidos pelo

_imprinting_ genômico, vem demonstrando diversos mecanismos de regulação da

expressão gênica, principalmente emnível pós transcricional. Um destes lncRNAs

que está envolvido principalmente com a metastase em câncer é o HOTAIR. O

melanoma tem sido utilizado como modelo de progressao do câncer por suas etapas

bem definidas e por isso já tem apresentado alguns lncRNAs envolvidos na

melanomagenese e progressão do melanoma, tal como o HOTAIR. Assim, neste

trabalho foi analisado a expressão de lncRNAs de amostras de melanócito e

melanoma, sendo que as amostras malignas representam as principais fases de

progressão deste tipo de câncer. Foram analisados os níveis de expressão relativa.

Além disso, foi realizado a expressão diferencial dos grupos representativos do

melanoma. Foram encontrados lncRNAs com valores de expressão e significância

(p-ajustado <0,01 e _fold change >1_ ) que podem ser indicativos de expressão

associada a progressão do melanoma. Os lncRNAs mais diferencialmente expressos

foram avaliados quanto a sua capacidade de interação proteína-RNA e literatura

científica disponível e então foram selecionados para posteriores ensaios funcionais.

Palavras chave: RNAs longos não codificadores, melanoma.

--- end of page=9 ---
## Página 11
**ABSTRACT**

Siena, A. D. D. **Analysis of long noncoding RNAs expression in melanoma cell**

**lines at different stages of tumor progression.** 2016. 111 f. Dissertação

(Mestrado) - Faculdade de Medicina, Universidade de São Paulo, Ribeirão Preto,

2016.

Evidence suggests that only about 2% of the genome encodes protein, but

most remaining 80% has transcriptional activity. Since they do not coding for proteins,

this fraction of the genome was considered 'junk DNA', However, recent studies and

post-ENCODE analisys has shown that significant part of these non-coding RNAs

play important roles in essential biological processes and in disease. Long non

coding RNAs (lncRNAs) although traditionally known for genomic imprinting, has

demonstrated several mechanisms of regulation of gene expression, especially at the

post transcriptional level. One of these lncRNAs that is involved primarily with

metastasis in câncer is HOTAIR. Melanoma has been used as a model of câncer

progression by its well-defined steps, and so it has been presented some lncRNAs

involved in melanoma progression and melanomagenese, as HOTAIR was

demonstrated. In this work it was analyzed the expression of lncRNAs of melanocyte

and melanoma samples, and malignant samples represent the main stages of

progression of this type of câncer. Relative expression levels were analyzed.

Furthermore, it was performed differential expression of representative melanoma

groups. lncRNAs found with expression values and significance (p-adjusted <0.01

and fold change> 1) may be indicative of expression associated with melanoma

progression. The lncRNAs more differentially expressed were evaluated for their

ability to interact protein-RNA and available scientific literature and then were

selected for further functional assays.

Keywords: Long noncoding RNAs, melanoma.

--- end of page=10 ---
## Página 12
**LISTA DE FIGURAS**

Figura 1 - Organização histológica da pele humana. ............................................. 23

Figura 2 – Taxas de incidencia e mortalidade por 100,000 habitantes nos Estados

Unidos da América. ................................................................................................. 25

Figura 3 – Modelo de progressão do câncer de pele tipo melanoma. Adaptado de

Vultur, A. (2013). ..................................................................................................... 27

Figura 4 **–** Representação da transcrição dos lncRNAs encontrados neste trabalho.

................................................................................................................................ 36

Figura 5 – Perfil do transcriptoma das 4 linhagens celulares de melanoma em

conjunto com linhagem de melanócito. ................................................................... 50

Figura 6 - Proporão de ncRNAs encontrados nas linhagens celulares, por amostra.

................................................................................................................................ 51

Figura 7–Proporção e tipos diferentes de lncRNAs encontrados nas amostras de

melanoma e melanócito. ......................................................................................... 53

Figura 8 – lncRNAs exclusivos e compartilhados entre as amostras. ..................... 54

Figura 9 – Níveis de expressão do lncRNA HOTAIR em diferentes linhagens de

melanócito e melanoma obtido por qPCR. .............................................................. 56

Figura 10 – MA plots do transcriptoma representando a comparação entre dois

grupos. .................................................................................................................... 58

Figura 11 - Mapa de distâncias das amostras em relação a análise da expressão

diferencial do transcriptoma total. ............................................................................ 59

Figura 12– Análise de componente principal (PCA) para todos os transcritos das

amostras.................................................................................................................. 60

Figura 13 **–** Número de lncRNAs superexpressos e subexpressos nas diferentes

comparações realizadas ......................................................................................... 61

Figura 14 – Mapa de distâncias das amostras em relação a análise da expressão

diferencial de lncRNAs. ........................................................................................... 62

Figura 15 – Volcano plots de lncRNAs diferencialmente expressos entre amostras de

melanoma e melanócito. ......................................................................................... 66

Figura 16 – Perfil de expressão dos lncRNAs diferencialmente expressos para as

amostras de melanoma e melanócito. ..................................................................... 67

Figura 17- Clusterização hierárquica entre MELC vs PRIM a partir dos os 30

lncRNAsque foram considerads mais superexpressos ........................................... 68

--- end of page=11 ---
## Página 13
Figura 18 - Clusterização hierárquica entre MELC vs MET a partir dos os 30

lncRNAsque foram considerads mais superexpressos. .......................................... 69

Figura 19 - Clusterização hierárquica entre MELC vs MET a partir dos os 30

lncRNAsque foram considerads mais superexpressos. .......................................... 69

Figura 20 – Análise de componente principal (PCA) para os lncRNAs. .................. 70

Stain. ....................................................................................................................... 71

--- end of page=12 ---
## Página 14
**LISTA DE TABELAS**

Tabela 1 – Incidência do melanoma no Brasil para o ano de 2014 nas diferentes

regiões do Brasil, considerando Estados e capitais. ............................................... 24

Tabela 2– Sequências dos primers utilizados na PCR semi quantitativa. ............... 47

Tabela 3 **–** Reads obtidas e reads mapeadas ao genoma referencia, por amostra **.**

................................................................................................................................ 49

Tabela 4 – Quantidade de RNAs diferentes encontrados, por amostra. ................ 52

Tabela 5 – Tipos de lncRNAs* encontrados nas amostras. .................................... 52

Tabela 6 – Número de reads das diferentes isoformas do HOTAIR nas amostras do

estudo. .................................................................................................................... 55

Tabela 7 – Abundância (FPKM) das diferentes isoformas do HOTAIR nas amostras

de melanócito e melanoma. .................................................................................... 56

Tabela 8 – Count reads para as diferentes isoformas do HOTAIR nas amostras de

melanócito e melanoma, ......................................................................................... 57

Tabela 9 - Os 30 lncRNAs mais diferencialmente expressos entre MELC x PRIM. 63

Tabela 10 **-** Os 30 lncRNAs mais diferencialmente expressos entre MELC x MET 64

................................................................................................................................ 65

--- end of page=13 ---
## Página 15
**LISTA DE ABREVIATURAS E SIGLAS**

3’ UTR Região 3’ não traduzida

3prime_overlapping_ncRNA RNA que suporta existência de transcritos

região 3' UTR

5’ UTR Região 5’ não traduzida

Antisense RNA que sobrepõe região genômica de

transcrito codificador na cadeia oposta de DNA

CPNM (ou NMSC) Câncer de pele não-melanoma

DNA Ácido Desoxirribonucleico

IG RNA RNA derivado de genes de imunoglobulinas

lincRNA RNA longo não codificante oriundo de regiões

intergênicas

lncRNA RNA longo não codificador

miRNA Micro-RNA

miscRNA RNA miscelânea, predito ser não codificador

por Rfam e miRBase

MM Melanoma metastático

mRNA RNA mensageiro

nt Núcleotídeo(s)

PCR Reação em Cadeia da Polimerase

Pseudo RNA RNA derivado de pseudogene

RT- qPCR Reverse Transcriptase - quantitatative PCR

Retained_intron RNA que sofreu splicing alternativo e manteve

sequências intronicas relativas a RNAs

codificadores

RGP Fase radial de crescimento

RNA Ácido Ribonucleico

RNA-seq Sequenciamento de RNA de nova geração

rRNA RNA ribossômico

--- end of page=14 ---
## Página 16
Sense_intronic lncRNA transcrito de introns de genes

codificadores que não sobrepõe nenhum exon

Sense_overlapping lncRNA que contém um gene codificador em

seu intron na mesma cadeia de DNA

snoRNA Pequeno RNA núcleolar

snRNA Pequeno RNA nuclear

TR RNA RNA derivado de genes de cadeia variável do

receptor de células T

tRNA RNA transportador

VGP Fase vertical de crescimento

3prime_overlapping_ncRNA RNA que suporta existência de transcritos

região 3' UTR

5’ UTR Região 5’ não traduzida

--- end of page=15 ---
## Página 17
**SUMÁRIO**

**1.** **INTRODUÇÃO ................................................................................................. 20**

1.1 A PELE HUMANA E OS MELANÓCITOS .................................................. 20

1.2 CÂNCER E PROCESSO CARCINOGÊNICO ............................................ 21

1.3 O CÂNCER DE PELE ................................................................................ 23

1.4 MELANOMA ............................................................................................... 24

_1.4.1_ _EPIDEMIOLOGIA ................................................................................ 24_

_1.4.2_ _PROGRESSÃO DO MELANOMA E METASTASE ............................. 26_

_1.4.3_ _MELANOMA EXTRA-CUTANEOS ...................................................... 27_

_1.4.4_ _FATORES DE RISCO ......................................................................... 28_

_1.4.5_ _GENÉTICA DO MELANOMA............................................................... 28_

1.5 O GENOMA HUMANO: COMPLEXIDADE E SEQUÊNCIASGENÉTICAS

NÃO CODIFICANTES .......................................................................................... 30

1.6 RNAs LONGOS NAO CODIFICADORES (lncRNAs) ................................. 35

1.7 RNAs LONGOS NAO CODIFICADORES NA HOMEOSTASE DA PELE

EAINDUÇÃO DO MELANOMA ............................................................................ 39

**2** **OBJETIVOS ..................................................................................................... 41**

2.1 OBJETIVO GERAL .................................................................................... 41

2.2 OBJETIVOS ESPECIFICOS ...................................................................... 41

**3** **MATERIAL E MÉTODOS ................................................................................. 42**

3.1 DECLARAÇÃO DE ÉTICA ......................................................................... 42

3.2 CULTIVO DE LINHAGENS CELULARES .................................................. 42

3.3 RNA-SEQ ................................................................................................... 43

_3.3.1_ _EXTRAÇÃO DE RNA .......................................................................... 43_

_3.3.2_ _ANÁLISE_ _DE_ _INTEGRIDADE_ _DO_ _RNA,_ _CONSTRUÇÃO_ _DA_

_BIBLIOTECA E SEQUENCIAMENTO .............................................................. 43_

3.4 ANÁLISE BIOINFORMATICA .................................................................... 44

--- end of page=16 ---
## Página 18
_3.4.1_ _CHAMADA DE BASES, MAPEAMENTO DAS SEQUÊNCIAS E_

_ANOTAÇÃO DE GENES E TRANSCRITOS .................................................... 44_

_3.4.2_ _QUANTIFICAÇÃO DE TRANSCRITOS E ANÁLISE DA EXPRESSÃO_

_DIFERENCIAL .................................................................................................. 45_

_3.4.3_ _UTILIZAÇÃO DE DADOS PÚBLICOS E TRATAMENTO DE ARQUIVOS_

_46_

3.5 SINTESE DE cDNA E PCR EM TEMPO REAL- QUANTITATIVA (qRT-PCR).

3.6 DESENHO DE PRIMERS E PADRONIZAÇÃO ......................................... 47

3.7 PCR SEMIQUANTITATIVA (PCR-SQ) ....................................................... 48

**4** **RESULTADOS ................................................................................................. 49**

4.1 TRANSCRIPTOMA DE LINHAGENS CELULARES DE MELANÓCITO E

MELANOMA ........................................................................................................ 49

4.2 ANÁLISE DE DADOS - BIOINFORMÁTICA .............................................. 49

_4.2.1_ _ANÁLISE QUANTITATIVA DO TRANSCRIPTOMA E DA QUALIDADE_

_DO SEQUENCIAMENTO ................................................................................. 49_

_4.2.2_ _ANÁLISE QUANTITATIVA DE LNCRNAS .......................................... 52_

_4.2.3_ _lncRNAs exclusivos e compartilhados entre as amostras ................... 53_

_4.2.4_ _ANÁLISE QUANTITATIVA DA EXPRESSÃO DO LNCRNA HOTAIR . 54_

_4.2.5_ _UTILIZAÇÃO DE DADOS PÚBLICOS E REAGRUPAMENTO DE_

_AMOSTRAS ...................................................................................................... 57_

_4.2.6_ _ANÁLISE DA EXPRESSÃO DIFERENCIAL DE TRANSCRITOS ....... 58_

_4.2.7_ _ANÁLISE_ _DE_ _COMPONENTE_ _PRINCIPAL_ _(PCA)_ _PARA_ _O_

_TRANSCRIPTOMA ........................................................................................... 60_

_4.2.8_ _ANÁLISE DA EXPRESSÃO DIFERENCIAL DE lncRNAS .................. 61_

_4.2.9_ _ANÁLISE DE COMPONENTE PRINCIPAL (PCA) DE LNCRNAS ...... 70_

_4.2.10_ _VALIDAÇÃOTÉCNICA POR PCR-SEMIQUANTITATIVA ................ 71_

**5** **DISCUSSÃO .................................................................................................... 72**

5.1 RNA-SEQ ................................................................................................... 72

--- end of page=17 ---
## Página 19
5.2 ANÁLISE DE DADOS QUANTITATIVOS DO TRANSCRIPTOMA DE

MELANOMA E MELANÓCITOS .......................................................................... 73

5.3 ANÁLISE DA EXPRESSÃO DO LNCRNA HOTAIR EM MELANOMA ....... 76

5.4 LNCRNAS COMPARTILHADOS E EXCLUSIVOS .................................... 78

5.5 EXPRESSÃO DIFERENCIAL DE GENES E TRANSCRITOS ................... 78

5.6 EXPRESSÃO DIFERENCIAL DE LNCRNAS ............................................ 79

5.7 ANÁLISE EXPLORATORIA DE DADOS .................................................... 80

5.8 SELEÇÃO DE LNCRNAS DIFERENCIALMENTE EXPRESSOS PARA

ESTUDOS FUNCIONAIS ..................................................................................... 81

**6** **CONCLUSÕES ................................................................................................ 83**

**7** **BIBLIOGRAFIA ................................................................................................ 84**

**ANEXO I................................................................................................................ 107**

--- end of page=18 ---
## Página 20
I n t r o d u ç ã o | **20**

**1.** **INTRODUÇÃO**

**1.1 A PELE HUMANA E OS MELANÓCITOS**

A pele humana adulta é composta por diversas células provenientes de

diferentes origens embrionárias . Durante o

desenvolvimento embrionário e brevemente após a gastrulação, a epiderme surge

como uma monocamada de células progenitoras a partir de células da neuro

ectoderme que irão formar a epiderme estratificada, folículos pilosos, glândulas

sebáceas e apócrinas . Os melanócitos, por sua vez,

compõem um grupo heterogêneo de células no corpo humano, que possuem em

comum o fato de serem derivados de células pluripotentes da crista neural

embrionária (melanoblastos) e a capacidade de produção de melanina (CICHOREK

et al., 2013).

Os melanócitos podem ser encontrados no sistema tegumentar, orelha

interna, coração, sistema nervoso, olhos de organismos vertebrados e

possívelmente em outros locais .

Melanócitos são responsivos a luz solar com o bronzeamento, e, em animais mais

simples, com a camulflagem, além de possuir extrema versatilidade e formar uma

rede foto-sensível que é capaz de ler as variações sazonais ambientais nos ciclos

de luz, regular e ajustar o ritmo circadiano . Já a pele, em sua

totalidade, é considerada o maior órgão do corpo humano, com aproximadamente

20 tipos celulares diferentes (Figura 1), e possui diversas outras funções, tais como:

a regulação da temperatura corporal e perda de água; estocagem de gordura;

produção de vitamina D; proteção contra infecções e lesões por raios ultra-violetas

(BRESSLER; BRESSLER, 1989; CHUONG et al., 2002; BLANPAIN; FUCHS, 2006;

AMERICAN CANCER SOCIETY, 2015).

--- end of page=19 ---
## Página 21
I n t r o d u ç ã o | **21**

**FIGURA 1 –** Organização histológica da pele humana. Representação das camadas que
formam a pele e os diferentes tipos celulares que compõem este órgão. Figura adaptada de
American Câncer Society (2015).

.

**1.2 CÂNCER E PROCESSO CARCINOGÊNICO**

Câncer é uma denominação ampla para uma série de doenças que possuem

em comum o fato de serem constituídas por um conjunto de células anormais, cuja

divisão celular está fora de controle e que podem se espalhar para outros tecidos.

De fato, o câncer pode ser considerado uma doença do genoma (YATES;

CAMPBELL, 2012). O modelo clássico de carcinogênese é tido como um processo

originado em uma unica célula, susceptível a múltiplas e sucessivas expansões

clonais, sendo guiadas pelo acúmulo de alterações genômicas (ou “mutações”) e

que são selecionadas preferencialmente pelo ambiente tumoral (NOWELL, 1976;

VOGELSTEIN; KINZLER, 1993; YATES; CAMPBELL, 2012). Segundo a teoria de

Alfred Knudson (1971), são necessárias pelo menos duas dessas mutações para

que o câncer se desenvolva . Um pouco mais tarde, o trabalho de

Peter Nowell (1976), expandiu a percepção de desenvolvimento e progressão

tumoral como consequência de múltiplas alterações genéticas e epigenéticas, e que

estas são requeridas no passo-a-passo para a expansão clonal de células tumorais

e desenvolvimento do tumor .

--- end of page=20 ---
## Página 22
I n t r o d u ç ã o | **22**

As alterações genéticas, por sua vez, podem ser resultado de diferentes tipos

de fatores, que podem ser distinguidos em dois principais grupos: fatores

carcinogênicos externos, como o tabaco , a radiação ultravioleta (DE

GRUIJL, 1999; NARAYANAN; SALADI; FOX, 2010) alguns tipos de alimentos e

hábitos alimentares ; ou

características biológicas intrínsecas, como mutações hereditárias patogênicas

, produção de _ROS_ - espécies

reativas de oxigênio ou desbalanço

do sistema imunológico . Mais

tarde, foi observado que alguns tipos de tumores podem apresentar quantidades

muito superiores de mutações não-sinônimas do que outros, tal como o melanoma

ou o câncer de pulmão, relevando-se a importância dos mutagênicos na patogênese

destes tumores – luz ultravioleta e tabaco, respectivamente (VOGELSTEIN et al.,

2013).

Além de alterações moleculares em diferentes etapas do câncer, existem

também alterações no micro-ambiente celular que permitem que o processo

carcinogênico se instale e avance. No início do século XXI, em busca desta

compreenssão, Hanahan & Weinberg (2000) elencaram os seis principais tipos de

alterações da fisiologia celular, que, coletivamente, explicariam os diversos

genótipos do câncer . Dez anos mais tarde, os

mesmos autores adicionaram quatro novas características, baseados nos avanços

do sequenciamento de nova geração (NGS) que renderiam então um quadro

conceitual para compreensão da biologia do câncer .

Notavelmente, essas habilidades adquiridas são: (I) evasão de apoptose; (II)

autossuficiencia em fatores de crescimento; (III) insensibilidade a fatores anti

crescimento; (IV) suporte a angiogênese; (V) potencial replicativo ilimitado; (VI)

invasão tecidual e metastase; (VII) desregulagem de metabolismo energetico; (VIII)

prevenção contra destruição imunológica; (IX) mutação e instabilidade genômica e

(X) inflamação promotora de tumor .

O processo metastático embora altamente ineficiente (poucas de várias

células que migram do tumor primário possuem sucesso em colonizar locais

distantes), é o responsável por cerca de 90% das mortes ocasionadas por câncer

, principalmente em situações em que estes são

--- end of page=21 ---
## Página 23
I n t r o d u ç ã o | **23**

resistentes a terapia convencional . Deste modo,

com o aumento da expectativa de vida e envelhecimento populacional, é cada vez

mais necessário meios de se entender os mecanismos subjacentes, detectar ou

controlar o câncer em seus estágios menos agressivos, evitando-se assim um

diagnóstico tardio e melhorando a sobrevivência dos pacientes

**1.3 O CÂNCER DE PELE**

O câncer de pele tem distribuição universal e trata-se do câncer de ocorrência

mais frequente na população brasileira . Devido à diversidade de

células presente na pele, este tipo de câncer é classificado de acordo com as células

que dão origem a neoplasia. De modo geral, o câncer de pele pode ser dividido em

dois tipos principais: do tipo melanoma e não melanoma. O câncer de pele não

melanoma ( _NMSK –_ do inglês, _non melanoma skin câncer_ ) possui origem

principalmente em células basais ou em células escamosas, sendo estes

denominados como carcinoma de células basais e carcinoma de células escamosas,

respectivamente (ALBERT; WEINSTOCK, 2003; REINHARD DUMMER, MARK R.

PITTELKOW, KEIJI IWATSUKI, ADÈLE GREEN, 2011). No Brasil, o _NMSK_

corresponde a aproximadamente 20% dos novos casos de câncer, contudo

apresenta altos índices de cura e baixa taxa de mortalidade .

Figura 1 - Organização histológica da pele humana.

--- end of page=22 ---
## Página 24
I n t r o d u ç ã o | **24**

Representação das camadas que formam a pele e os diferentes tipos celulares que
compõem este órgão. Figura adaptada de American Câncer Society (2015).

**1.4 MELANOMA**

**1.4.1 EPIDEMIOLOGIA**

O câncer de pele do tipo melanoma é originário de alterações genéticas em

melanócitos, possui baixa frequência – cerca de 5% dos casos de câncer de pele –

mas apresenta uma alta letalidade, em torno de 80% (American Câncer Society,

2014; INCA, 2002; Miller e Mihm, 2006). A alta mortalidade associada ao melanoma

se deve principalmente à sua capacidade de desenvolver metástases nos linfonodos

regionais e órgãos longínquos, além de possuir eficiência terapêutica limitada (INCA,

2002; MacKie, Hauschild e Eggermont, 2009).

Nos Estados Unidos, estima-se que em 2014 serão contabilizados

aproximadamente 76.100 novos casos de melanoma entre ambos os sexos, com

estimativa de aproximadamente 9.710 mortes . Já no Brasil,

são estimados para o mesmo ano cerca de 5.890 novos casos de melanoma entre

ambos os sexos , sendo que as maiores taxas estimadas em homens

e mulheres encontram-se na Região Sul (TABELA 1).

Tabela 1 – Incidência do melanoma no Brasil para o ano de 2014 nas diferentes
regiões do Brasil, considerando Estados e capitais.
Estimativa das taxas brutas de incidência por 100 mil habitantes. Tabela adaptada
de INCA, 2014.

**Estimativa dos Casos Novos**
**Homens** **Mulheres**

**Região**

**Estados** **Capitais** **Estados** **Capitais**

**Taxa** **Taxa** **Taxa** **Taxa**
**Casos** **Casos** **Casos** **Casos**
**Bruta** **Bruta** **Bruta** **Bruta**
NORTE 80 0,91 70 1,52 70 0,58 60 0,87
NORDESTE 440 1,65 150 2,54 330 1,12 120 1,47
CENTRO
210 2,96 40 3,06 140 1,96 40 2,64
OESTE

SUDESTE 1.310 3,19 530 5,32 1.510 3,49 750 6,7
SUL 920 6,55 160 9,23 880 6,03 180 8,9
TOTAL 2.960 3,03 950 4,33 2.930 2,85 1.150 4,57

--- end of page=23 ---
## Página 25
I n t r o d u ç ã o | **25**

De modo geral, nas últimas décadas parece existir um aumento de 4-6% na

incidência anual de melanoma em diversas regiões do planeta, como Europa,

Oceania e América do Norte (REINHARD DUMMER, MARK R. PITTELKOW, KEIJI

IWATSUKI, ADÈLE GREEN, 2011). A mortalidade do melanoma também

acompanha o crescimento da incidência (Figura 2), sendo que as regiões do corpo

mais afetadas pelo melanoma podem variar. A distribuição geral dos casos é mais

presente em costas e ombros masculinos e lábios inferiores femininos (MAGNUS,

1981; OSTERLIND; HOU-JENSEN; MØLLER JENSEN, 1988; MÅSBÄCK et al.,

1997; ANDERSEN; DAVIS, 2013); Contudo, em outro método possível de análise,

cuja distribuição de melanoma é ajustada pela área de ocorrência, ambos os sexos

apresentam maiores taxas de incidência na região facial .

Figura 2 – Taxas de incidencia e mortalidade por 100,000 habitantes nos Estados
Unidos da América.
Adaptado de Surveillance, Epidemiology, and End Results (SEER) Program and the
National Center for Health Statistics (2015).

O melanoma é a doença com pior prognóstico dentre os tumores cutâneos e

apresenta também grande impacto econômico . Nos Estados

Unidos, por ano são gastos cerca de 2.4 bilhões de dólares no tratamento do

melanoma . Os gastos no Brasil envolvidos

no diagnóstico e tratamento do melanoma, em seus diversos estágios, foram

avaliados somente nas ultimas décadas . O estudo de Souza et al.,

--- end of page=24 ---
## Página 26
I n t r o d u ç ã o | **26**

(2009) relatou que os estágios iniciais 0, I e II da doença compreendem

aproximadamente 4,2% (no SUS) e 1, 3% (convênios particulares) do custo total com

a doença, já os estágios III e IV consomem 95,8% e 98,7%, respectivamente

. Deste modo, percebe-se que o diagnóstico em estágios iniciais

de melanoma além de aumentar a possibilidade de tratamento e cura, poderia reduzir

consideravelmente os encargos tanto para o sistema público de saúde, como para o

sistema privado .

**1.4.2 PROGRESSÃO DO MELANOMA E METASTASE**

O melanoma apresenta uma sequência de etapas bem definidas por

evidências clínicas e histopatológicas, progredindo de lesões proliferativas benignas,

passando por melanomas primários sem evidências de metástase, chegando a

lesões invasivas primárias e, finalmente, metástase . De fato, as

etapas de progressão e metástase do melanoma (Figura 3) é retratada em maiores

detalhes pelo clássico modelo de Clark . Neste modelo, são

assumidos seis passos principais na tumorigênese do melanoma, sendo eles: (I)

nevo melanocítico comum; (II) nevo melanocítico com hiperplasia melanocítico

lentiginosa, ou seja, diferenciação aberrante; (III) nevo melanocítico com a

diferenciação aberrante e atipia nuclear melanocítica, ou seja, a displasia

melanocítica; (IV) fase de crescimento radial de melanoma primário (RGP); (V) fase

de crescimento vertical de melanoma primário (VGP); e (VI) o melanoma metastático

(MM) por fim .

--- end of page=25 ---
## Página 27
I n t r o d u ç ã o | **27**

Figura 3 – Modelo de progressão do câncer de pele tipo melanoma. Adaptado de
Vultur, A. (2013).

Contudo, a metástase e os mecanismos de progressão do melanoma são

processos dinâmicos, que ainda estão revelando caminhos menos lineares e muito

mais complexos do que se conhecia até então (DAMSKY; THEODOSAKIS;

BOSENBERG, 2014). Essa perspectiva permite enxergar o modelo linear de

melanoma e sua progressão como uma via para a malignidade, ao mesmo tempo

em que surgem evidências da disseminação celular para longe da lesão primaria

precocemente e não como exclusividade de melanoma metastático (DAMSKY;

THEODOSAKIS; BOSENBERG, 2014).

**1.4.3 MELANOMA EXTRA-CUTANEOS**

Melanomas que não se originam na pele (extra-cutâneos/não cutâneos) são

tumores raros, totalizando entre 4% a 5% de todos os melanomas primários, e cujo

desenvolvimento carece de associações com danos provocados pela exposição ao

sol, história familiar ou nevos (popularmente conhecido como “pintas”) precursores

. Existem ocorrências de melanomas extra

cutâneos em diversos locais, tais como seios nasais e paranasais, cavidade oral,

órgãos genitais femininos, trato digestivo, esôfago, meninges e nos olhos (THOELKE

et al., 2004).

Segundo Hussein (2008), os melanomas extra-cutâneos podem ser agrupados

em quatro grupos principais: (I) melanomas oculares; (II) melanomas mucosais; (III)

melanomas metastáticos; e (IV) melanomas de outros órgãos, que são

--- end of page=26 ---
## Página 28
I n t r o d u ç ã o | **28**

extremamente raros . Entre os melanomas extra-cutâneos, os mais

comuns são o melanoma ocular e o melanoma mucosal, sendo que o primeiro possui

maior taxa de ocorrência (chegando a 70% dos casos), e o segundo possui maior

taxa de metástase (cerca de 95%), sendo maior até mesmo de que o próprio

melanoma cutâneo .

**1.4.4 FATORES DE RISCO**

Em termos de fatores ambientais, a exposição a luz solar (predominantemente

raios UV) apresenta dados consistentes de associação ao melanoma (PLEASANCE

et al., 2010; BERGER et al., 2012), sendo possível notar uma flutuação nessa

incidência de acordo com algumas características, tais como: pessoas com pele

clara possuem em média 15% maiores chances de desenvolver melanoma

; migrantes de pele clara que migram de altas para

baixas latitudes possuem taxas de melanoma maiores do que residentes nativos

; pacientes acometidos por Xeroderma

Pigmentosum (XP) – uma doença genética associada a incapacidade de reparo no

DNA por lesões induzidas pela luz ultra-violeta (UV) – possuem risco 1000 vezes

maior de desenvolver melanoma do que as demais pessoas (KRAEMER et al.,

1994); medidas fenotípicas de sensibilidade ao sol (pele clara, sardas ou facilidade

de se “queimar” ao sol) indicam pelo menos duas vezes mais riscos de melanoma

em todas as populações ; e além disso, existem estudos com

modelos animais que associam intimamente a radiação UV ao desenvolvimento do

melanoma (NOONAN et al., 2001; REINHARD DUMMER, MARK R. PITTELKOW,

KEIJI IWATSUKI, ADÈLE GREEN, 2011).

.

**1.4.5 GENÉTICA DO MELANOMA**

Dentre as alterações genéticas de alto risco para desenvolvimento de

melanoma, podemos encontrar o gene supressor tumoral CDKN2A (Cyclin

Dependent Kinase Inhibitor 2A), que codifica dois transcritos para proteínas

supressoras tumorais via _splicing_ alternativo - através da utilização de promotores

alternativos e exons iniciais – resultando em diferentes _Open_ _Reading Frames_

(ORFs) e nas proteínas sem homologia de aminoácidos p16 [INK4a ] e p14 [ARF] (CHIN;

--- end of page=27 ---
## Página 29
I n t r o d u ç ã o | **29**

GARRAWAY; FISHER, 2006; HODIS et al., 2012). Esse gene, cuja deleção de seu

_lócus_ (9p21) está associada ao melanoma familial (CANNON-ALBRIGHT et al.,

1992; NANCARROW et al., 1993; PETTY et al., 1993; HODIS et al., 2012) também

pode apresentar mutações de linhagem germinativa (HUSSUSSIAN et al., 1994;

GRUIS et al., 1995; HARLAND et al., 1997). Além disso, o gene CDK4 (Cyclin

Dependent Kinase 4), que codifica o alvo primário da proteína p16 [INK4a], parece

também estar envolvido com o melanoma familial . Contudo,

mutações na linhagem germinativa do gene CDKN2A ainda são consideradas como

- principal evento no desenvolvimento de melanoma familial (CHIN; GARRAWAY;

FISHER, 2006; PETERS, 2008).

Existem genes que também já foram associados com o melanoma não

familial, tal como genes envolvidos no reparo de DNA, da família gênica XP

(REINHARD DUMMER, MARK R. PITTELKOW, KEIJI IWATSUKI, ADÈLE GREEN,

2011), que também estão relacionados ao Xeroderma Pigmentosum e possuem alta

correlação com desenvolvimento de melanoma (KRAEMER et al., 1994; KRAEMER,

1997). Além disso, deleções ou mutações no gene supressor de tumor PTEN

(Phosphatase and Tensin Homolog) também estão associadas ao desenvolvimento

e progressão de melanoma (CELEBI et al., 2000; WU; GOEL; HALUSKA, 2003;

DONG et al., 2014).

Dentre as alterações genéticas esporádicas, uma das principais descobertas

foi à associação de mutações no gene BRAF (B-Raf proto-oncogene,

serine/threonine kinase) à melanomagênese – ou seja, a origem e desenvolvimento

do melanoma _._ O gene BRAF encontra-se no lócus 7q34

e codifica uma proteína quinase serina/treonina que atua na via MAPK (Mitogen

Activated Protein Kinases) transmitindo sinais externos para o núcleo celular, sendo

já associado a diversos tipos de câncer (DAVIES et al., 2002; ASCIERTO et al.,

2012). No melanoma maligno, mutações neste gene estão presentes em torno de

50% dos casos (DAVIES et al., 2002; KUMAR et al., 2003; ASCIERTO et al., 2012;

HODIS et al., 2012; JANG; ATKINS, 2013; HÉLIAS-RODZEWICZ et al., 2015), sendo

que a mutação mais frequente (cerca de 90%) encontra-se no códon 600 desta

proteína (BRAF V600E), e que afeta os domínios quinase e a conformação ativa da

proteína . Mutações

--- end of page=28 ---
## Página 30
I n t r o d u ç ã o | **30**

em outros genes da família RAF (ARAF ou CRAF) aparentam não estar envolvidos

no desenvolvimento do melanoma .

Além disso, cerca de 1/5 dos melanomas cutâneos apresentam mutações

dominantes no gene NRAS ( _neuroblastoma RAS viral oncogene homolog_ ) que

resultam em ganho de função deste oncogene (LEE; CHOI; KIM, 2011; FUNCK

BRENTANO et al., 2016). Mutações nesse gene têm sido associadas com

instabilidade cromossômica e cujos níveis de alelos mutantes estão aumentados

durante a progressão metastática do melanoma .

A principal mutação neste gene é a substituição de uma leucina por uma glutamina

na posição 61 da proteína, sendo que mutações em outras isoformas (HRAS ou

KRAS) são consideradas raras em melanoma (WHITWAM et al., 2007; FURUE;

KADONO, 2016).

**1.5 O GENOMA HUMANO: COMPLEXIDADE E SEQUÊNCIAS GENÉTICAS**

**NÃO CODIFICANTES**

Desde os primeiros achados sobre a herança e expressão de características

biológicas (MENDEL, 1865) até os mais recentes estudos moleculares e novas

tecnologias de sequenciamento de material genético (DERRIEN et al., 2012;

SPICUGLIA et al., 2013; GUO et al., 2015), houveram significativos avanços. Em

destaque, estão as características e funções de DNA, RNA e proteínas, e as relações

que estes possuem entre si. Uma das principais conjunturas a integrar esses

conceitos foi o Dogma Central da Biologia Molecular, que define o sentido do fluxo

da informação genética como sendo DNA  RNA  PROTEÍNA .

Nesta perspectiva, podemos observar o DNA como responsável por armazenar a

informação genética, a proteína como efetora das atividades celulares, e o RNA

apenas como um intermediário carregando informação de uma molécula a outra

. Existe, portanto, este viés histórico em que vemos

proteínas e o DNA como principais componentes da célula e do genoma,

principalmente pela relativa facilidade em identificar e estudar genes codificantes de

proteínas e seus produtos .

Ainda antes da elaboração do Dogma Central da Biologia Molecular, um

raciocínio pode ter influenciado a nossa percepção acerca das moléculas celulares,

--- end of page=29 ---
## Página 31
I n t r o d u ç ã o | **31**

quando foi elaborada a teoria “um gene – uma enzima”, em que um trecho de DNA,

para ser considerado como gene, deveria possuir capacidade de codificar uma unica

proteína . Hoje, sabemos que um gene pode dar origem a

mais de uma proteína (LANDER et al., 2001; HUMAN GENOME SEQUENCING

CONSORTIUMINTERNATIONAL, 2004), que uma proteína funcional pode ser

composta por polipeptídios de diferentes genes (SOWMYA; ANITA; KANGUEANE,

2011; HARDISON, 2012), e que muitos genes não possuem como função a produção

de proteínas .

É importante ressaltar o papel de alguns tipos de RNAs que, embora não

codifiquem proteínas, são bastante conhecidos por atuarem no processo de síntese

de proteínas, direta ou indiretamente, tais como: RNAs ribossômicos (rRNAs), que

participam da formação do complexo de tradução de proteínas; RNAs

transportadores (tRNAs), que carregam aminoácidos e paream-se especificamente

por trincas no mRNA para a síntese polipeptídica; pequenos RNAs nucleares

(snRNAs), envolvidos em diversos processos e principalmente no mecanismo de

_splicing_ de pre-mRNAs para formação de mRNAs maduros _;_ e pequenos RNAs

nucleolares (snoRNAs) que atuam no processamento e modificação química de

rRNAs (HOLLEY et al., 1965; LERNER; STEITZ, 1979; MATTICK; MAKUNIN, 2006;

ALBERTS, 2015).

A complexidade do genoma humano ficou evidente quando, há menos de

duas décadas atrás, surpreendentemente foi revelado que o genoma humano possui

aproximadamente 22.000 genes codificantes de proteínas – o que representa

apenas 2% de cerca de 3 bilhões de núcleotídeos contidos no DNA (Human Genome

Sequencing ConsortiumInternational, 2004; Lander et al., 2001). Quando o genoma

humano é comparado com o de outros organismos, podemos notar certa variação

no número de genes codificantes de proteínas: alguns eucariotos apresentaram

números muito próximos do genoma humano, tal como o mamífero _Mus musculus_

ou a Brassicaceae _Arabidopsis thaliana_, em que cada um possui aproximadamente

25.000 genes ; outros eucariotos

apresentam números de genes menores, tal como o nematódeo _Caenorhabditis_

_elegans_ com cerca de 19.000 genes ou o artropode _Drosophila melanogaster_ com

13.000 genes, respectivamente ; e ainda

outros eucariotos mais simples que apresentam números muito maiores de genes

--- end of page=30 ---
## Página 32
I n t r o d u ç ã o | **32**

codifcantes, tal como o protozoário _Paramecium tetraurelia_ com aproximadamente

40.000 genes ou o microcrustáceo _Daphnia pulex_ com pelo menos 30.000 genes

.

A caracterização do conjunto de genes humanos, em condições de saúde e

doença, embora recente na história da genética, sempre encontrou-se cadenciada

pela limitação tecnológica e métodológica. Essa limitação, contudo, tentou ser

superada recentemente pela utilização de novas tecnologias de sequenciamento –

como o sequenciamento de nova geração (NGS) – e análises realizadas por novas

abordagens e ferramentas de bioinformática (MEYERSON; GABRIEL; GETZ, 2010;

ZHANG et al., 2011). Com estes novos dados provenientes de tecnologias

emergentes, houveram indagações sobre o papel desempenhado pelo restante do

genoma e que foi atribuído a essas regiões não codificantes. Estes segmentos de

DNA não codificante, por muito tempo ficaram conhecidos como “DNA lixo”, conceito

originalmente proposto por Susumu Ohno , e genericamente utilizado

para descrever regiões que não estavam envolvidas na produção de proteínas e das

quais não se tinha conhecimento sobre suas funções .

Neste sentido, um dos projetos de maior impacto foi o projeto ENCODE ( _The_

_ENCyclopedia Of DNA Elements_ ), com algumas importantes constatações

. Entre as principais novidades, estão: (I) definição de que a

maior fração do genoma humano (80,4%) participa, no mínimo, de um evento

relacionado a RNA e/ou cromatina; (II) primatas possuem elementos específicos e

com evidencia de seleção negativa, predizendo capacidade funcional; (III) muitas

variantes que são não codificantes, e estão presentes em sequências genômicas

individuais, também se encontram em regiões funcionais anotadas pelo projeto

ENCODE; (IV) e que polimorfismos de núcleotídeo único (SNPs) que estão

associadas com doenças, marcadamente por estudos GWAS ( _Genome-wide_

_association study_ ), são enriquecidos dentro de elementos funcionais não codificantes

. Além disso,

outros estudos chegaram a resultados similares e que podem suportar os dados do

projeto ENCODE, além de sugerir que grande parte da transcrição pervasiva

genômica possa ter funcionalidade (BIRNEY et al., 2007; KAPRANOV et al., 2007;

BERRETTA; MORILLON, 2009; CLARK et al., 2011; DJEBALI et al., 2012).

--- end of page=31 ---
## Página 33
I n t r o d u ç ã o | **33**

Além do ENCODE, outros estudos baseados na tecnologia de

sequenciamento de RNA de nova geração (RNA-seq) demonstraram que transcritos

de regiões não codificantes são majoritários entre os RNAs (excetuando-se rRNA)

de células humanas (KAPRANOV et al., 2010; ST. LAURENT; WAHLESTEDT;

KAPRANOV, 2015). Além disso, devido às novas métodologias já citadas, foi

possível que novos conjuntos de dados de transcriptomas se expandissem,

principalmente de consórcios genômicos como o _Functional Annotation of_

_Mammalian Genome_ - FANTOM , ou o _Genotype-Tissue_

_Expression_ - GTEx .

É cada vez maior o número de evidências sobre a função que RNAs não

codifcantes de proteínas (ncRNAs) possuem na regulação da expressão gênica em

diversos níveis, e seu papel fundamental nos processos celulares e desenvolvimento

do organismo, sendo portanto também conhecidos como RNAs regulatórios (EDDY,

2001; ERDMANN et al., 2001; MORRIS; MATTICK, 2014). Os ncRNAs possuem

diversas características que os tornam moléculas regulatórias ideais, tal como

possuírem mobilidade, síntese e degradação rápidas, capacidade de se ligar a

proteínas estruturais ou regulatórias, bem como ao DNA e outros RNAs através da

complementaridade de bases . Além disso, é

sugerido que a transcrição _per se_ tem atuação importante na regulação da expressão

gênica ao alterar a conformação da cromatina .

Dentre os RNAs regulatórios, o grupo que mais teve destaque em eucariotos

até então foi o de _small RNAs_ (sRNAs), por terem evoluído como maneira de proteger

- genoma de ameaças internas e externas, e assim suprimir materiais genéticos

indesejados . Os sRNAs são classificados em três

tipos: small interfering RNA (siRNA), PIWI-interacting RNA (piRNA) e microRNA

(miRNA), e são definidos de acordo com seu comprimento (de até 30 nt), sua

associação com proteínas Argonautas (AGO) e quanto a sua função (ISHIZU; SIOMI;

SIOMI, 2012; HA; KIM, 2014). Os siRNAs são derivados de dsRNA (RNA de cadeia

dupla, do inglês _RNA double stranded_ ) possuem em media 21 nucleotídeos (nt) de

comprimento e atuam na supressão pós-transcricional de transcritos e transposons,

além de defesa antiviral . Já os piRNAs são derivados de elementos

intergênicos repetitivos no genoma, conhecidos como piRNA _clusters_, possuem

tamanho variavel (24 – 30 nt) e sua principal função é silenciar elementos

--- end of page=32 ---
## Página 34
I n t r o d u ç ã o | **34**

transponíveis em linhagens germinativas (ISHIZU; SIOMI; SIOMI, 2012; HA; KIM,

2014). Os miRNAs são gerados a partir de pequenos _hairpins_ de RNA, possuem

cerca de 22 nt de comprimento, e sua principal atividade é regular negativamente os

níveis de mRNAs alvos .

Notavelmente, os miRNAs tem chamado a atenção da comunidade científica

mundial nas ultimas décadas por seu papel na modulação da expressão gênica

. Para a efetiva regulação da expressão gênica, os

miRNAs não atuam isoladamente, mas participam da composição do complexo

ribonúcleoproteico RISC (do inglês - _RNA-induced silencing complex_ ). Assim, eles

atuam como ‘guias’ através principalmente do pareamento de suas bases na região

3’UTR do mRNA alvo, permitindo a ação de proteínas AGO e do complexo RISC na

repressão traducional, deadenilação e decaimento de mRNA (AMERES; ZAMORE,

2013; HA; KIM, 2014). O seu modo de agir, contudo, é dependente do tipo de

complementaridade das sequências do mRNA alvo e do miRNA: se o pareamento

acontecer de modo parcial poderá induzir a repressão traducional ou instabilidade

do mRNA, enquanto que o pareamento completo leva o mRNA a degradação (HE;

HANNON, 2004). Desde sua descoberta em _C. elegans_, há mais de duas décadas

até o presente momento, são conhecidos 1881

[miRNAs anotados no genoma humano (http://www.mirbase.org/, acessado em](http://www.mirbase.org/)

20/03/2016), e sua caracterização em doenças, tal como doenças relacionadas ao

sistema imunológico ou neurogenerativas, é cada vez mais detalhado (LI;

KOWDLEY, 2012).

O papel dos miRNAs como oncogenes ou genes supressores de tumor e sua

atuação no desenvolvimento de tumores é bem estabelecido .

Já são descritos diversos tipos de miRNAs cuja inibição pode estimular o

crescimento celular e inibição de apoptose . Atualmente, a

desregulação da expressão de miRNAs e o processo tumoral são extremamente

correlacionados, para diversos tipos de câncer, tais como: glioblastoma

, câncer de mama e de pulmão (LIN;

YU; YANG, 2010), carcinoma de tiróide (HE et al., 2005), câncer colorretal

(SCHETTER; OKAYAMA; HARRIS, ) e de próstata , entre

diversos outros (CALIN; CROCE, 2006; RUAN; FANG; OUYANG, 2009; HAYES;

PERUZZI; LAWLER, 2014; LIN; GREGORY, 2015).

--- end of page=33 ---
## Página 35
I n t r o d u ç ã o | **35**

**1.6 RNAs LONGOS NAO CODIFICADORES (lncRNAs)**

Dentre os RNAs regulatorios, os RNAs longos não-codificadores (em inglês,

_long noncoding RNAs_ - lncRNAs) se mostram cada vez mais envolvidos na regulação

da expressão gênica, tal como o lncRNA XIST (do inglês, X _inactive specific_

_transcript_ ), que é um dos mais estudados, e atua em mecanismos epigeneticos da

compensação de dose em mamíferos (BROWN et al., 1991; PRENSNER;

CHINNAIYAN, 2011). Existem outros exemplos bem conhecidos, tal como os

lncRNAs AIR ( _antisense of IGF2R non-protein coding_ RNA), que atua regulando um

_cluster_ de genes autossômicos do cromossomo 17 (SLEUTELS; ZWART; BARLOW,

2002), e H19 (H19, _imprinted maternally expressed transcript_ ), que atua no

crescimento celular , sendo ambos importantes para o

_imprinting_ genômico (NAGANO et al., 2008; CHEN; DHUPELIA; SCHOENHERR,

2009).

De modo genérico, os lncRNAs podem ser definidos como transcritos

endógenos que apresentam tamanho >200 nt de comprimento, e que não tenham

sido preditos como portadores de região codificadora de proteínas (Derrien et al.,

2012). Em sua maior parte, os lncRNAs são transcritos pela RNA polimerase II

(também ocorre pela RNA polimerase III), sofrem splicing, poliadenilação na região

3’ (cauda poli-A) e recebem capeamento (cap 5’) de 7-metil-guanosina na

extremidade 5’ .

Na era pós-ENCODE, para melhor entendimento sobre a biogênese e função

dos lncRNAs foram realizados estudos de caracterização dos aspectos biológicos e

genômicos por meio de comparação com genes codificantes de proteínas

(MERCER; MATTICK, 2013; MUDGE; FRANKISH; HARROW, 2013; ULITSKY;

BARTEL, 2013). Deste modo, foram elencadas as principais semelhanças entre

estes tipos de transcritos, tais como: vias de síntese, perfis de modificação de

histona, _splicing,_ influência de pressão seletiva (principalmente em regiões

promotoras) e comprimentos de exons/introns; além do mais, as diferenças mais

marcantes presentes em lncRNAs, como: predominância no núcleo e cromatina,

padrão de expressão em menor quantidade e mais específica nos tecidos

.

--- end of page=34 ---
## Página 36
I n t r o d u ç ã o | **36**

A classificação de lncRNAs, particularmente, carece de classificação

conceitual não ambígua, levando a desafios de anotação e interpretação dos dados

obtidos do transcriptoma .

Embora sejam relativamente recentes os estudos realizados com lncRNAs, até o

presente momento são anotados 15941 genes de lncRNAs humanos, que podem

ser encontrados e analisados no banco de dados públicos GENCODE – versão 24,

[(http://www.gencodegenes.org/stats/archive.html#a24, acessado em 14/11/2015).](http://www.gencodegenes.org/stats/archive.html#a24)

Deste total, somente cerca de 180 lncRNAs (~1%) foram anotados funcionalmente

[(http://lncrnadb.org/, acessado em 25/03/2016). Estes números reforçam os desafios](http://lncrnadb.org/)

que existem na análise destes lncRNAs, quando comparados com os transcritos

codificantes de proteínas (AMARAL et al., 2011; MUDGE; FRANKISH; HARROW,

2013; CHU; SPITALE; CHANG, 2015; QUEK et al., 2015). Os 5 principais tipos de

lncRNAs encontrados nas amostras deste trabalho, e sua possível representação

genômica encontra-se abaixo (Figura 4).

Figura 4 **–** Representação da transcrição dos lncRNAs encontrados neste trabalho.
As caixas brancas largas simbolizam os genes (Exons) e as caixas mais finas
representam os introns. As setas indicam origem e sentido da transcrição.

Embora muitos lncRNAs tenham sido identificados, é difícil afirmar que tenham

sido completamente anotados para todos os organismos, bastando observar a

crescente anotação destes conforme os anos

[(http://www.gencodegenes.org/stats/archive,](http://www.gencodegenes.org/stats/archive) acessado em 14/11/2015). Os

--- end of page=35 ---
## Página 37
I n t r o d u ç ã o | **37**

lncRNAs já foram identificados em diversos organismos com relativa abundância,

desde eucariotos invertebrados como _C. elegans_ e levedura

, bem como em organismos

vertebrados como _Danio rerio_ _, Gallus gallus_ (LI et al., 2012), e

em camundongo . Estes estudos com modelos animais,

além de se tratarem de uma viabilidade para avaliação de mecanismos moleculares

_in vivo,_ são úteis para estudos sobre doenças e papel evolutivo dos lncRNAs

(PONTING; OLIVER; REIK, 2009; CHODROFF et al., 2010; KARRETH et al., 2011;

PAULI et al., 2012). Neste sentido, os lncRNAs podem constituir uma característica

ancestral do sistema regulatório dos metazoários que evoluíram antes mesmo da

divergência entre os clados de poríferos e eumetazoários

Com isso, embora teoricamente recentes, os lncRNAs se revelaram como uma

fundamental parte da informação genômica dos organismos (MORRIS; MATTICK,

2014), e que já demonstraram papéis fundamentais em muitos processos biológicos.

Entre os principais mecanismos de atuação estão: interação com outros fatores e

formação dos complexos de modificação de cromatina (KHALIL et al., 2009; TSAI et

al., 2010; GUTTMAN et al., 2011); competição endógena com mRNA por sítios alvo

de reconhecimento e ligação de miRNA (CESANA et al., 2011; KARRETH et al.,

2011; SALMENA et al., 2011; SUMAZIN et al., 2011; TAY et al., 2011); auxilio no

recrutamento de RNA para vias de degradação ; e atuação

como isca para fatores de transcrição ou de _splicing_ (KINO et al., 2010; TRIPATHI et

al., 2010).

Deste modo, por meio de ampla expressão e versatilidade, os lncRNAs podem

ser considerados reguladores chaves da expressão gênica, bem como exercem

importante influencia no desenvolvimento do câncer . A atuação dos

lncRNAs na biogênese do câncer como responsável pela função oncogênica ou de

supressor tumoral já foi relatada diversas vezes (HUARTE; RINN, 2010;

PRENSNER; CHINNAIYAN, 2011). Dentre os lncRNAs já relatados como

oncogênicos, pode ser destacado o lncRNA MALAT1 ( _metastasis associated lung_

_adenocarcinoma transcript 1_ ), que possui ~ 8,5 kb e desempenha papel fundamental

na proliferação celular, migração e invasão (JI et al., 2003). Este lncRNA está

superexpresso nos tumores de pulmão, próstata, fígado cólon e mama (JI et al.,

2003; LUO et al., 2006; LIN et al., 2007; GUFFANTI et al., 2009; SCHMIDT et al.,

--- end of page=36 ---
## Página 38
I n t r o d u ç ã o | **38**

2011; NIE et al., 2012). Além disso, outros como o lncRNA PRNCR1 ( _prostate câncer_

_non-coding RNA1_ ) ou o PCGEM1 (PCGEM1, _prostate-specific transcript_ ), estão

altamente expressos em amostras de câncer de próstata (SRIKANTAN et al., 2000;

CHUNG et al., 2011).

Já para os transcritos supressores tumorais, um dos lncRNAs mais estudados

é o MEG3 ( _maternally expressed_ 3), que é um regulador positivo da proteína P53

( _tumor protein p53_ ), e cuja expressão está inativada em tumores de glândula

pituitária , meningioma e

carcinoma de tireóide . Além disto, existem outros lncRNAs

relacionados a proteína P53, como lincRNA-p21, que apresenta aumento de sua

expressão ao ser induzido por P53 responsiva a danos no DNA (HUARTE et al.,

2010; HALL et al., 2015). Outro lncRNA associado a danos no DNA é o PANDA (P21

_associated ncRNA DNA damage activated_ ), que não pode ser ativado na ausência

de P53, pois esta se liga diretamente ao locus do gene CDKN1A ( _cyclin-dependent_

_kinase inhibitor_ 1A), promovendo a parada do ciclo celular e regulando o controle do

crescimento celular . Existem muitos lncRNAs relacionados

a carcinogênese e, como observado até o momento, os mecanismos de ação são

diversos. Caracterizar os domínios de interação de lncRNAs, bem como

compreender os mecanismos destes na tumorigênese, metástase e progressão do

câncer são desafios que requerem maiores investigações .

Portanto, embora o genoma dos mamíferos seja transcrito de modo pervasivo e a

funcionalidade para os lncRNAs ainda seja controversa, existem lncRNAs bem

estudados que permitem inferir importantes funções e processos mecanisticos

destas moléculas . Além disso, mesmo que a

maior parte dos lncRNAs seja transcrita, existem poucos destes com funções ou

características descritas . Assim, existe muito a

se conhecer ainda sobre este tipo de transcrito e ainda há muito para ser

compreendido sobre a complexa biologia dos lncRNAs.

--- end of page=37 ---
## Página 39
I n t r o d u ç ã o | **39**

**1.7 RNAs LONGOS NAO CODIFICADORES NA HOMEOSTASE DA PELE E**

**A INDUÇÃO DO MELANOMA**

Recentemente, o número de estudos voltados para identificação e

caracterização de lncRNAs no câncer de pele, revelaram importantes atuações

destas moléculas no desenvolvimento deste tipo de câncer. Segundo Hombach

&Kretz (2013), podemos dividir lncRNAs entre aqueles envolvidos com a

manutenção da homeostase da pele e aqueles que regulam a transição para estados

enfermos .

Na manutenção da homeostase, o lncRNA ANCR ( _anti-differentiation_ ncRNA)

apresenta papel regulatório na repressão do programa de diferenciação epidermal,

mantendo um estado indiferenciado na camada basal da epiderme (KRETZ et al.,

2012). A propósito, já foi demonstrado que o bloqueio da expressão de ANCR

endógeno resulta na diferenciação de osteoblastos, enquanto sua superexpressão

inibe esta diferenciação . Além disto, o lncRNA TINCR ( _terminal_

_differentiation-induced_ ncRNA) também já foi apresentado como controlador da

diferenciação epidermal por mecanismos pós-transcricionais, através da interação

com mRNAs de genes importantes, determinantes em doenças cutâneas (KRETZ et

al., 2013).

Já no caso de lncRNAs envolvidos em doenças, um dos primeiros identificado

em melanoma é o lncRNA BANCR ( _BRAF-activated non-coding RNA_ ), que está

altamente expresso em melanomas malignos (LI et al., 2014). Este lncRNA possui

693 pb, está localizado no cromossomo 9 e sua repressão através de siRNA reduz

a migração de células de melanoma . Além

disso, o lncRNA intrônico SPRY4-IT1 é derivado do gene SPRY4 ( _sprouty RTK_

_signaling antagonist 4_ ) e foi encontrado em baixa expressão em melanócitos

humanos normais, mas se apresenta enriquecido em células tumorais de melanoma,

sendo relacionado a invasão, proliferação e apoptose destas células (KHAITAN et

al., 2011; MAZAR et al., 2014).

Como descrito anteriormente, os recentes avanços tecnológicos culminaram na

descoberta de novos lncRNAs envolvidos em processos biológicos, bem como em

diversos tipos de câncer. Com este crescente cenário, os lncRNAs envolvidos no

surgimento e progressão de diversos tipos de câncer, e mais recentemente, no

melanoma, começaram a ser revelados. Portanto, a análise de lncRNAs no

--- end of page=38 ---
## Página 40
I n t r o d u ç ã o | **40**

transcriptoma de modelos de progressão tumoral de melanoma passa a ser uma

maneira eficiente de identificação de lncRNAs envolvidos no processo tumorigênico

e metastático.

Levando em consideração a existência de lncRNAs envolvidos na regulação da

expressão gênica em situações de saúde e de câncer, hipotetizamos que devem

existir de novos lncRNAs que possam estar associados ao surgimento e progressão

do melanoma.

--- end of page=39 ---
## Página 41
O b j e t i v o s | **41**

**2 OBJETIVOS**

**2.1 OBJETIVO GERAL**

Identificar e caracterizar a expressão de lncRNAs que possam estar

associados aos mecanismos de desenvolvimento do câncer, em linhagens celulares

de melanoma humano em diferentes estágios de um modelo _in vitro_ de progressão

do câncer.

**2.2 OBJETIVOS ESPECIFICOS**

- Avaliar quantitativamente a expressão de lncRNAs em linhagens celulares de

melanócitos, melanoma primário e melanoma metastático;

- Identificar os níveis de expressão do lncRNA HOTAIR e verificar se este

lncRNA esta correlacionado com a progressão deste modelo de melanoma

para estágios mais avançados;

- Avaliar e selecionar lncRNAs que estejam diferencialmente expressos em

linhagens celulares de melanócito e melanoma e com potencial envolvimento

em processos biológicos relacionados ao câncer para realização de estudos

funcionais.

--- end of page=40 ---
## Página 42
R e s u l t a d o s | **42**

**3 MATERIAL E MÉTODOS**

**3.1 DECLARAÇÃO DE ÉTICA**

Este trabalho foi aprovado em comitê de ética específico do Hospital das

Clínicas da Faculdade de Medicina de Ribeirão Preto da USP - HCFMRP/USP sob

- número CAAE 42991615.8.0000.5440 e dispensa de termo de consentimento livre

e esclarecido por trabalhar com linhagens celulares já estabelecidas (Apêndice I).

**3.2 CULTIVO DE LINHAGENS CELULARES**

Para realização deste estudo foram utilizadas linhagens celulares que

representam as principais fases do modelo de progressão do melanoma. Estas

linhagens celulares são provenientes do instituto Wistar (The Wistar Institute,

Philadelphia) e foram gentilmente cedidas pela Profa. Dra. Enilza Maria Espreafico

do Laboratório de Biologia Celular e Molecular do Câncer (FMRP-USP). As etapas

da progressão do melanoma e as respectivas linhagens celulares que representam

- modelo são: melanócito (MELC) composto pela linhagem primaria FM308, extraída

de prepúcio de neonato sem displasia; melanoma primário (PRIM), em que constam

as linhagens celulares WM35, WM1552 e WM902; e melanoma metastático (MET),

representado pela linhagem WM9.

As linhagens celulares de melanoma foram cultivadas em meio composto TU

(80% de meio de cultura MCDB-153, 20% de meio de cultura Leibovitz’s L-15,

5μg/mL de Insulina e 1.6mM de CaCl2) suplementado com 2% de Soro Fetal Bovino

(SFB) e mantidas em atmosfera úmida contendo 5% de CO2 e temperatura de 37°C.

A linhagem de melanócito foi cultivada em meio para cultivo de melanócitos MEDIUM

254 CF (Thermo Fischer Scientific, Waltham, MA, USA), e mantida sob as mesmas

condições de umidade e temperatura.

--- end of page=41 ---
## Página 43
R e s u l t a d o s | **43**

**3.3 RNA-SEQ**

**3.3.1 EXTRAÇÃO DE RNA**

A extração do RNA foi realizada utilizando-se o kit de extração _AllPrep_

_DNA/RNA/miRNA Universal Kit (QIAGEN, Venlo, Holanda)_, seguindo as orientações

do fabricante. A quantificação inicial das amostras de RNA bruto foi realizada

utilizando 2μL de RNA bruto para análise de densidade óptica, e sua pureza foi

atestada pela razão 260/280nm, sendo estas medidas realizadas no

espectofotometro NanoDrop (Thermo Fischer Sientific, Waltham, MA, USA). O RNA

bruto foi ainda submetido a eletroforese em gel de agarose 1,5% para verificar

possível degradação, atestada pela visualização de bandas especificas (RNA 18S e

28S).

**3.3.2 ANÁLISE DE INTEGRIDADE DO RNA, CONSTRUÇÃO DA**

**BIBLIOTECA E SEQUENCIAMENTO**

Para análise da integridade do RNA, foi realizada a quantificação através do

Sistema RNA QuantiFluor (Promega Corporation), em que corantes fluorescentes se

ligam ao RNA e permitem a quantificação de pequenas frações de RNA em solução,

sendo utilizado principalmente por se tratar de método extremamente sensível para

aplicações da biologia molecular. Foi utilizado 300ng de RNA para avaliação de sua

integridade através do equipamento Bioanalyzer 2100 (Agilent Technologies, Santa

Clara, CA, USA). Este equipamento atribui às amostras um valor de integridade do

RNA – _RNA Integrity Number_ (RIN) – baseado nos valores obtidos por eletroforese

realizada em _chip_, e cujo software analisa fluorescência versus tamanho/migração,

resultando em um eletroferograma para cada amostra. Somente amostras com RIN

≥7 foram utilizadas para a preparação da biblioteca, que foi construída utilizando o

kit de preparo de amostra _TruSeq Stranded Total RNA LT Sample Prep Kit (Illumina_

_Inc.)._

Esta plataforma e subsequente protocolo são amplamente utilizados para esta

finalidade e apresentam bons resultados quando comparados a outros (LEVIN et al.,

2010). A partir do RNA total extraído das linhagens foi realizado a fragmentação e

depleção do rRNA utilizando-se seleção _RiboZero (_ Illumina Inc.,San Diego, CA,

USA). Em seguida foi sintetizado o DNA complementar (cDNA), utilizando

--- end of page=42 ---
## Página 44
R e s u l t a d o s | **44**

hexâmeros randômicos e a _enzima Superscript II (Invitrogen, Carlsbad, CA)_ . O cDNA

foi purificado utilizando-se esferas paramagnéticas _(AMPure XP beads, Beckman_

_Coulter)_ . Foram ligados adaptadores e realizada uma PCR para enriquecer

seletivamente os fragmentos de cDNA na biblioteca.

A clusterização foi realizada utilizando o equipamento com sistema

automatizado _cBot_ . A clusterização pelo cBot amplifica isotermicamente fragmentos

de cDNA que foram capturados por oligonúcleotídeos adaptadores complementares

que estejam covalentemente ligados à superfície da _flowcell._ As bibliotecas diluídas

e clusterizadas foram sequenciadas com o TruSeq SBS kit v5, _single-read_ de 72

ciclos em equipamento _Genome Analyzer Iix._ Todos os equipamentos e reagentes

utilizados para o RNA-seq foram obtidos de Illumina Inc.,San Diego, CA, USA, e

foram utilizados de acordo com seus protocolos de utilização (Illumina Inc.,San

Diego, CA, USA).

**3.4 ANÁLISE BIOINFORMATICA**

**3.4.1 CHAMADA DE BASES, MAPEAMENTO DAS SEQUÊNCIAS E**

**ANOTAÇÃO DE GENES E TRANSCRITOS**

As imagens obtidas pelo sequenciador foram tratadas e convertidas para

arquivos com sequências de núcleotídeos e informações de qualidade das bases

nitrogenadas (arquivos do formato “.bcl”). Através do software CASAVA v.1.8

( _Illumina_ ) os arquivos “.bcl” foram convertidos para arquivos “FASTQ” que são

compatíveis com os algoritmos de mapeamento. Em seguida, foi utilizada a

ferramenta “FASTQC” para controle e verificação da qualidade dos dados de

sequências _._

Desta forma os dados brutos foram devidamente processados e alinhados

com o genoma de referência hg19 (UCSC) utilizando o algoritmo _“Tophat” v.2.0.3_

__ . O TopHat alinha as _reads_ de RNA-Seq com

- genoma de referência utilizando o alinhador de _reads_ curtas _Bowtie2_ (Langmead

and Salzberg, 2012) e analisa os resultados de mapeamento para identificar junções

de _splicing_ entre os éxons. O arquivo de saída será no formato “.BAM” (SAM tools;

Li et al., 2009), e este conterá toda a informação do alinhamento realizado.

--- end of page=43 ---
## Página 45
R e s u l t a d o s | **45**

A anotação dos transcritos, isto é, associação de sequências genéticas

(dados brutos das amostras) às IDs de genes e transcritos de bancos de dados, foi

baseada nos dados públicos do projeto GENCODE _Release_ 19 (GRCh37). O

consorcio GENCODE para anotação definitiva de elementos funcionais no genoma

humano é considerado um dos principais projetos de anotação do genoma humano

. Através do download de arquivos “.gtf” que possuem dados

de localização genômica para cada transcrito ou gene, foi possível identificar em

cada amostra os transcritos já conhecidos. O GENCODE possui em seu completo

banco de dados um conjunto de genes anotados (ANEXO I) automaticamente e/ou

manualmente pelos grupos ENSEMBL e HAVANA/VEGA, respectivamente

.

**3.4.2 QUANTIFICAÇÃO DE TRANSCRITOS E ANÁLISE DA EXPRESSÃO**

**DIFERENCIAL**

Após mapeamento das _reads_, foi utilizada a ferramenta _HTSeq count_

, que processa dados de RNA-seq através da

contagem de _reads_ que não sobrepõem os genes, para estimar as abundâncias dos

transcritos. Foi utilizada a ferramenta _SAMtools_ (LI et al., 2009)para conversão dos

arquivos no formato “BAM” para “SAM” – formato _input_ padrão para o _HTSeq count_ .

Esta abordagem pode fazer com que os valores possam ser menores do que aqueles

relatados por outros instrumentos. De fato, esta característica é importante, pois esta

ferramenta é primariamente indicada para utilização em expressão diferencial de

genes. Deste modo, torna-se necessário o descarte de _reads_ ambíguas para evitar

que o sinal diferencial em um gene apareça em outro gene que se sobrepõe

(http://www-huber.embl.de/HTSeq/doc/count.html).

Para este estudo, a análise da expressão diferencial e processamento dos

dados foram realizados utilizando pacotes disponíveis na linguagem de programação

estatística R versão 3.2.2 . O pacote utilizado para manipulação

e obtenção desses dados foi o _DESeq2_, que encontra-se disponível na plataforma

_Bioconductor_ . Este pacote permite testar a

expressão diferencial pelo uso de modelos generalizados de distribuição binomial

negativa e estimar a dispersão e _fold change_ logarítmico (LOVE; HUBER; ANDERS,

2014).

--- end of page=44 ---
## Página 46
R e s u l t a d o s | **46**

**3.4.3 UTILIZAÇÃO DE DADOS PÚBLICOS E TRATAMENTO DE**

**ARQUIVOS**

Para viabilizar a significância estatística de determinadas análises, foi

realizado o _download_ de dados públicos do repositóriopúblico internacional _Gene_

_Expression Omnibus_ (GEO). Esta plataforma arquiva e distribui livremente dados

demicroarranjo, sequenciamento de última geração e outros tipos de dados

genômicos funcionais de alto rendimento submetidos pela comunidade científica

(http://www.ncbi.nlm.nih.gov/geo/, acessado em 22/10/2015). Foram baixados dados

de sequênciasnúcleotidicas de linhagens celulares de melanócito (n=1), melanoma

primário (N=1) e melanoma metastático (N=6). Essas linhagens celulares de

melanoma são bem estabelecidas, sendo representante do melanoma primário a

linhagem celular A375 e do melanoma metastático A2058, c32, MalMe3M,

SKMEL28, SKMEL5 e WM2664. Todos estes dados são provenientes do trabalho

de Pawlikowski _et al_ . (2013), e estão disponíveis on-line.

Os dados provenientes do repositório foram transferidos para nosso servidor

central no formato “.sra “. Para possibilitar a utilização destes dados com as amostras

deste trabalho foi necessário realizar a conversão dos arquivos para o formato

“.fastq”, sendo então compatives com os passos seguintes a serem realizados

posteriormente. Esta conversão foi realizada utilizando-se a ferramenta SRA Toolkit

(http://www.ncbi.nlm.nih.gov/Traces/sra/sra.cgi?cmd=show&f=software&m=softwar

e&s=software, acessado em 03/10/2015). É valido lembrar que a escolha destes

dados levou em consideração a compatibilidade de plataformas utilizadas em ambos

os trabalhos, bem como a escolha da metologia de sequenciamento.

**3.5 SINTESE DE cDNA E PCR EM TEMPO REAL- QUANTITATIVA (qRT-**

**PCR).**

Para quantificação dos valores relativos de abundância do lncRNA HOTAIR

foi utilizado RNA total (de acordo com a concentração de cada amostra) para

transcrição reversa e produção de volume final de 25ul de cDNA em concentração

de 500 ng/ul, através do kit _High-Capacity cDNA Reverse Transcription Kit_ (Applied

Biosystems). Assim, foi preparado o cDNA para realização de qRT-PCR realizada

--- end of page=45 ---
## Página 47
R e s u l t a d o s | **47**

em equipamento 7500 Fast Real-Time PCR System (Thermo Fisher Scientific,

Waltham). Foram utilizadas sondas provenientes da Life Technologies (Life

Technologies, Carlsbad, Califórnia, EUA) para o Hotair. As amostras e o controle

endógeno foram realizadas em duplicatas. O controle endógeno utilizado foi

HPRT1( _hypoxanthine phosphoribosyltransferase_ 1). O seguinte ciclo foi utilizado:

95oC (10 minutos), seguidos de 40 ciclos de 95oC (15 segundos) e 60oC (1 minuto) **.**

**3.6 DESENHO E PADRONIZAÇÃO DE PRIMERS**

Foi selecionado um mRNA e dois lncRNAs encontrados nas amostras

(incluindo um diferencialmente expressso) para validação da expressão nas

amostras de melanoma. Os primers para estes lncRNAs foram desenhados

utilizando a ferramenta _Primer3_ (KORESSAAR; REMM, 2007; UNTERGASSER et

al., 2012) e testados quanto à capacidade de especificidade e pareamento com a

[ferramenta computacional In-Silico PCR (https://genome.ucsc.edu/cgi-bin/hgPcr).](https://genome.ucsc.edu/cgi-bin/hgPcr)

Estes padrões utilizados permitem otimizar o design de primers para os alvos

(APÊNDICE B e C). As sequências dos primers estão apresentadas na tabela 2.

Tabela 2– Sequências dos primers utilizados na PCR semi quantitativa.

**NOME DO GENE** **ID DO GENE** **ID DO TRANSCRITO** **SEQUENCIA**
SSU72 (codificante) ENSG00000160075 ENST00000291386 F: 5'-gactcacgtgaagcttccag-3'

R: 5'-acaggtatgtcgggaagtgc-3'
SSU72
ENSG00000160075 ENST00000378726 F: 5'-aggggagaggtctgggtaga-3'
(intron_retained)

R: 5'-acaggtatgtcgggaagtgc-3'

AC017074 (lincRNA) ENSG00000227359 ENST00000424612 F: 5'-agagtcccaccttcaaagca-3'

R: 5'-acttgaactgggaggcagag-3'

TUBB (controle) ENSG00000196230 ENST00000327892 F: 5'-tcaacactttcttcagtgaaacg-3'

R: 5'-agtgccagtgcgaacttcatc -3'

--- end of page=46 ---
## Página 48
R e s u l t a d o s | **48**

**3.7 PCR SEMIQUANTITATIVA (PCR-SQ)**

Foi utilizada a técnica da PCR-SQ para verificar a expressão parcial dos

transcritos selecionados e validação dos achados. Foi realizada a diluição seriada

de cDNA das amostras WM35 e WM1552 em agua esteril e estas foram submetidas

a eletroforese em gel de agarase (1,5%). Embora esta técnica não permita uma

quantificação absoluta (tal como uma qPCR), é possível estimar a amplificação das

moléculas em cada amostra, pois o produto de PCR final é relativo à fase

exponencial (em que o número de cópias é função da quantidade inicial de

moléculas). Foram realizadas diluições seriadas, iniciando com a diluição de 20 μL

de cDNA em 20 μL de H2O estéril, homogeneizando, retirando 20 μL e repetindo o

procedimento até obter as diluições para 1:2, 1:4, 1:8, 1:16, 1:32, 1:64 e 1:128. Após

a ultima diluição o volume final excedente foi descartado.

A PCR foi realizada utilizando-se 12,5 μL do mix JumpStart REDTaq

ReadyMix PCR Reaction Mix (Sigma-Aldrich Company), 1,5 μL de primer _forward_,

1,5 μL de primer _reverse_, e 7,5 μL de H2O. O seguinte ciclo foi utilizado para a

realização da PCR: 95oC (10 minutos), seguidos de 40 ciclos de 94oC (5 minutos),

94oC (1 minuto), temperatura de _annealing_ (1 minuto), 72oC (1 minuto) e 72oC (5

minutos).

--- end of page=47 ---
## Página 49
D i s c u s s ã o s | **49**

**4 RESULTADOS**

**4.1 TRANSCRIPTOMA DE LINHAGENS CELULARES DE MELANÓCITO E**

**MELANOMA**

**4.2 ANÁLISE DE DADOS - BIOINFORMÁTICA**

**4.2.1 ANÁLISE QUANTITATIVA DO TRANSCRIPTOMA E DA**

**QUALIDADE DO SEQUENCIAMENTO**

A acurácia da chamada de bases foi avaliada pela escala de qualidade Phred,

e, então, as reads foram mapeadas com o genoma referência, obtendo-se média de

mapeamento de 93,1% do total de reads obtidas (Tabela 3).

Tabela 3 **–** Reads obtidas e reads mapeadas ao genoma referencia, por amostra **.**

_**Reads**_ **FM308** **WM35** **WM1552** **WM902** **WM9**

_**Input**_ 56615826 55502396 58453123 77051232 130360832

_**Mapped**_ 53208928 52863166 55531941 73128789 112623682

**Total** 94.0% 95.2% 95.0% 94.9% 86.4%

A partir das _reads_ mapeadas, primeiramente foi realizado a quantificação dos

transcritos. Para facilitar a análise e compreensão dos dados, foram feitas triagens

através de filtros personalizados e agrupamentos dos transcritos semelhantes. Deste

modo, inicialmente houve separação dos RNAs codificantes dos transcritos ncRNAs.

Na analise do transcriptoma, foi encontrado um maior número de mRNAs em

relação aos ncRNAs, sendo totalizado um valor absoluto 329873 e 172215

transcritos, respectivamente (Figura 5). Na fração dos RNAs não codificadores de

proteínas, os lncRNAs estão majoritarios em abundância quando comparados com

os demais ncRNAs, chegando a somar 95% dos transcritos dessa fração (Figura 5).

No gráfico de pizza da esquerda há a comparação dos RNAs codificantes (em preto)

versus ncRNAs (em cinza). No gráfico de pizza da direita podemos ver a identificação

--- end of page=48 ---
## Página 50
D i s c u s s ã o s | **50**

da fração respectiva de cada tipo de ncRNA encontrado nas amostras, com destaque

para o valor mais abundante de lncRNAs.

Para a análise mais bem detalhada da composição do transcriptoma não

codificante das linhagens celulares, os transcritos foram separados entre lncRNAs e

“ _smalls_ ncRNAs - sRNAs”. O grupo de sRNAs é composto por: pequenos RNAs

nucleares (snRNAs); pequenos RNAs núcleolares (snoRNAs); microRNAs

(miRNAs); RNAs ribossomicos (rRNAs) e RNAs miscelania (miscRNA). Todos esses

smalls ncRNAs foram avaliados em conjunto com demais transcritos de menor

importancia para este trabalho como pseudo_RNAs, IG_RNAs e TR_RNAs (Figura

5). Nesta avaliação, houve prevalência da expressão de pseudo_RNAs (em média

88,2%), seguido pela expressão de miscRNAs (em média 5,6%) e com os demais

transcritos em relativas baixas abundâncias (Figura 6 e Tabela 4). Entre os lncRNAs,

podemos observar a prevalência do tipo _retained_intron_ nas linhagens celulares

sendo seguido em abundância pelo transcrito do tipo antisense e lincRNA. Os

demais tipos de RNAs foram encontrados em abundâncias relativamente menores.

Figura 5 – Perfil do transcriptoma das 4 linhagens celulares de melanoma e uma
linhagem de melanócito.

--- end of page=49 ---
## Página 51
D i s c u s s ã o s | **51**

Figura 6 - Proporão de ncRNAs encontrados nas linhagens celulares, por amostra.
A fração mais abundante é de miRNAs, possuindo valores acima de 75% em todas
as amostras.

--- end of page=50 ---
## Página 52
D i s c u s s ã o s | **52**

Tabela 4 – Quantidade de RNAs diferentes encontrados, por amostra.
Valores representam número de IDs únicos para cada tipo de RNA encontrado.

**snRNA** **snoRNA** **rRNA** **miscRNA** **miRNA** **IG_RNA** **pseudo_RNA** **TR_RNA**

**FM308** 34 27 23 55 10 8 1088 2
**WM35** 33 21 20 51 13 20 1160 7
**WM902** 91 56 28 128 39 42 1420 11
**WM1552** 38 26 23 81 15 36 1326 19
**WM9** 117 69 35 164 48 58 1613 19

**4.2.2 ANÁLISE QUANTITATIVA DE LNCRNAS**

A análise da fração de ncRNAs permitiu identificar a presença majoritária de

lncRNAs (Figura 5). As diferentes classes de lncRNAs foram identificadas de acordo

com a anotação para tipos de transcritos utilizada pelo GENCODE/ENSEMBL/VEGA

e então analisadas entre as amostras.

Dentro da classe lncRNAs, foi observado a prevalência em número de

transcritos do tipo _retained_intron_, com um total de 109815 transcritos. O segundo

mais abundante tipo de transcrito encontrado foi do tipo _antisense_, com 28562

transcritos, seguido pelos demais tipos de transcritos e suas respectivas

quantificações: _lincRNA_ (23152), _sense_intronic_ (1675), _sense_overlapping_ (871) e

_3prime_overlapping_ncrna_ (65) (Figura 7).

Tabela 5 – Tipos de lncRNAs* encontrados nas amostras.

3prime_overlapping

_ncrna

antisense lincRNA Retained_

intron

sense_

intronic

sense_

overlapping

FM308 12 4882 3472 21165 292 140

WM35 13 5063 3576 21527 248 151

WM902 13 6176 5147 22119 387 185

WM1552 12 5750 4778 22368 338 186

WM9 15 6691 6179 22636 410 209

*Classificação baseada no GENCODE

--- end of page=51 ---
## Página 53
D i s c u s s ã o s | **53**

Figura 7–Proporção e tipos diferentes de lncRNAs encontrados nas amostras de
melanoma e melanócito.

**4.2.3 lncRNAs exclusivos e compartilhados entre as amostras**

Para identificar lncRNAs exclusivos e compartilhados entre as amostras foram

analisados todos os transcritos expressos e produzido o diagrama de Venn. O

resultado encontrado foi de que todas as amostras apresentaram expressão de

transcritos exclusivos (Figura 8). As linhagens celulares e suas respectivas

--- end of page=52 ---
## Página 54
D i s c u s s ã o s | **54**

quantificações de lncRNAs exclusivos foram: FM308 (362), WM9 (1032), WM35

(349), WM902 (65) e WM1552 (1550). Um total de 25448 lncRNAs foram

compartilhados entre todas as amostras de melanoma e melanócito. As linhagens

celulares de melanoma (excetuando-se o melanócito) apresentaram 1698 lncRNAs

compartilhados. O maior número de lncRNAs compartilhados entre duas amostras é

- das linhagens mais avançadas de melanoma (WM9 e WM902), com um total de

1769 lncRNAs compartilhados.

Figura 8 – lncRNAs exclusivos e compartilhados entre as amostras.

**4.2.4 ANÁLISE QUANTITATIVA DA EXPRESSÃO DO LNCRNA HOTAIR**

O lncRNA HOTAIR ( _HOX transcript antisense RNA_ ) vem sendo amplamente

estudado e aparece em altos níveis de expressão em diversos tipos de câncer, sendo

envolvido com o processo de invasão e progressão tumoral, metastase e prognóstico

ruim tanto _in vitro,_ quanto _in vivo_ (WU et al., 2014) _._ O gene HOTAIR está localizado

no _cluster_ do gene homeobox C (HOXC) no cromossomo 12, sendo co-expresso com

os genes HOXC. O lncRNA HOTAIR é repressor do gene homeobox D (HOXD) e

notavelemente promotor de metastase em câncer de mama devido a sua interação

com o Complexo Repressivo Polycomb 2 (PRC2) atraves de metilação (H3K27me3)

--- end of page=53 ---
## Página 55
D i s c u s s ã o s | **55**

de histonas . Nosso

grupo demonstrou recentemente o papel do HOTAIR em linhagens celulares

tumorais e sua capacidade de desencadear a transição epitelio-mesenquimal (EMT),

provendo _insights_ sobre os mecanismos de ação deste lncRNA (PÁDUA ALVES et

al., 2013). Em revisão a literatura, foi encontrado em trabalhos anteriores que o

HOTAIR também possui associação ao melanoma .

A análise comparativa da expressão do HOTAIR no RNA-seq e sua

abundância foi estimada por duas ferramentas bioinformáticas diferentes: HTSeq,

que retornou baixos valores de _count reads_ para as amostras (Tabela 6); e Cufflinks,

que apresentou valores de abundância relativa ( _Fragments Per Kilobase of exon per_

_Million fragments mapped_ - FPKM) também em níveis relativamente baixos para as

isoformas de HOTAIR (Tabela 7).

Segundo o banco de dados do Ensembl, o gene HOTAIR apresenta 5

isoformas. Destas, apenas uma apresentou expressão relativamente alta: trata-se

do transcrito ENST00000424518.1, que possui 2421 pb e 7 exons, sendo

considerado a maior isoforma do gene HOTAIR. Se analisarmos a expressão desta

isoforma (mais relevante devido a sua abundância) nas amostras por HTSeq, e

arbitrariamente atribuirmos um limiar de expressão relativa acima de 25 _count reads,_

será possível observar todas as amostras de melanoma estão acima deste valor e o

melanócito permance com valor muito baixo (Tabela 6).

Tabela 6 – Número de _count reads_ das diferentes isoformas do HOTAIR nas
amostras do estudo.

**Linhagens celulares**

**ENSEMBL ID** **FM308** **WM35** **WM1552** **WM902** **WM9**

ENST00000424518.1 2 36 28 69 76

ENST00000425595.1 0 0 1 2 2

ENST00000439545.1 0 0 0 5 5

ENST00000453875.1 0 0 0 0 0

ENST00000455246.1 0 0 0 0 0

--- end of page=54 ---
## Página 56
D i s c u s s ã o s | **56**

Tabela 7 – Abundância relativa normalizada (FPKM) das diferentes isoformas do
HOTAIR nas amostras de melanócito e melanoma.

**Linhagens celulares**

**ENSEMBL ID** **FM308** **WM35** **WM1552** **WM902** **WM9**

ENST00000424518.1 0.0120703 0.414033 0.231938 0.327005 0.24327

ENST00000425595.1 - 0.176054 0.127027 0.228906 0.13606

ENST00000439545.1 - 0.082129 - 4,77E-15 1,15E-18

ENST00000453875.1 - 8,03E-03 1,00E-13 7,56E-04 4,59E-04

ENST00000455246.1 - 3,22E+00 6,99E-02 2,70E-01 2,72E-01

Deste modo, para confirmar a baixa expressão relativa de HOTAIR, foi

realizada uma PCR real time (RT- qPCR) nas linhagens celulares utilizadas neste

estudo e adicionalmente foram utilizadas outras 5 linhagens de melanoma que

seguem o mesmo modelo de progressão tumoral, para efeitos comparativos

somente nesta análise (Figura 9). Os valores de _fold change_ ( _fold change_ =2 [-ΔΔct] ) do

HOTAIR obtidos pela RT-qPCR demonstraram estar de acordo com os dados de

baixa expressão relativa obtidos pelo RNA-seq (Tabela 6 e Tabela 7).

Figura 9 – Níveis de expressão do lncRNA HOTAIR em diferentes linhagens de
melanócito e melanoma obtido por RT-qPCR (fold change=2-ΔΔct). Os asteriscos
em vermelho correspondem as linhagens celulares utilizadas no RNA-seq neste
estudo e as demais são apenas para efeito comparativo.

--- end of page=55 ---
## Página 57
D i s c u s s ã o s | **57**

**4.2.5 UTILIZAÇÃO DE DADOS PÚBLICOS E REAGRUPAMENTO DE**

**AMOSTRAS**

Para análises estatísticas significativas dos dados obtidos pelo RNA-seq,

foram utilizados dados públicos adicionais de 8 linhagens celulares (1 melanócito, 1

melanoma primário e 6 melanomas metastáticos). Para esta escolha, foi observada

a equidade de plataforma e protrocolos, ou seja, a compatibilidade em ser dados de

RNA-seq, com captura de lncRNAs e sequenciamento realizado por protocolos e

aparelhos _Illumina_ . Esses dados estão depositados no

repositório público _Gene Expression Omnibus_ (GEO), cujas sequências estão

disponíveis sobre o código GSE46818. Assim, os grupos reorganizados em conjunto

comos dados públicos passaram a possuir as seguintes quantidades de amostras:

melanócitos (n=2), melanoma primário (n=4) e melanoma metastático (n=7). As

amostras de melanócito, melanoma primário e melanoma metastático foram

abreviadas por MELC, PRIM e MET, respectivamente.

Com as novas amostras incorporadas, cada uma recebeu uma abreviação

(em relação ao seu grupo) e um número para distinção intragrupo. Primeiramente,

foi verificada a relativa abundância do HOTAIR em suas diferentes isoformas. Assim,

se mantivermos o mesmo limiarde 25 _count reads_ utilizado anteriormente _,_ - grupo de

melanoma primário apresenta todas as amostras acima deste valor, enquanto no

grupo de melanoma metastático as amostras ficam abaixo de 60% (TABELA 8).

Tabela 8 – _Count reads_ para as diferentes isoformas do HOTAIR nas amostras de
melanócito e melanoma. Tabela gerada a partir dos dados obtidos pela ferramenta
computacional HTSeq, contendo os valores também de dados públicos obtidos do
repositório GEO.

**Ensembl ID**

ENST00000424518.1 2 6 69 28 36 47 76 0 10 8 36 110 100

ENST00000425595.1 0 0 2 1 0 2 2 0 0 0 0 0 0

ENST00000439545.1 0 0 5 0 0 4 5 0 0 0 0 1 1

ENST00000453875.1 0 0 0 0 0 0 0 0 0 0 0 0 0

ENST00000455246.1 0 0 0 0 0 0 0 0 0 0 0 0 0

--- end of page=56 ---
## Página 58
D i s c u s s ã o s | **58**

**4.2.6 ANÁLISE DA EXPRESSÃO DIFERENCIAL DE TRANSCRITOS**

Primeiramente, foram analisados os dados do transcriptoma total. Para

realizar a expressão diferencial dos transcritos nas linhagens celulares, foram

utilizados os valores da quantificação de transcritos obtidos pelo _HTSeq_ . Foram

considerados transcritos diferencialmente expressos aqueles que apresentaram aos

requisitos de significância ( _p-value_ ajustado = _padj_ < 0.01) e nível de expressão ( _Fold_

_change_ = 1<log2Fold-change<-1). Foi mantida a seguinte divisão dos grupos:

melanócitos (MELC), melanoma primário (PRIM) e melanoma metastático (MET).

Para efeitos de comparação, foi realizado o agrupamento do grupo melanoma

primário com melanoma metastático, dando origem ao grupo melanoma geral

(MELN). Para uma visão geral desta etapa do experimento, foi verificada a relação

entre intensidade dos níveis de expressão dos transcritos e a diferença media entre

os dois conjuntos de dados em comparação (Figura 10).

Figura 10 – MA plots do transcriptoma representando a comparação entre dois
grupos. No eixo X, o valor médio da quantificação e no eixo Y a diferença entre eles.
Cada transcrito é representado por um ponto. Pontos vermelhos = padj < 0.01.

--- end of page=57 ---
## Página 59
D i s c u s s ã o s | **59**

Para cada comparação, foram observados os seguintes valores de expressão

diferencial: MELC x PRIM, com 1003 transcritos superexpressos e 114

subexpressos; MELC x MET, com 1232 transcritos superexpressos e 116

subexpressos; MELC x MELN, apresentando 1251 transcritos superexpressos e 241

subexpressos; e PRIM x MET, com um total de 8 transcritos superexpressos e 4

subexpressos. Para verificar a distancia entre as amostras dos diferentes grupos, foi

utilizada a medida de distância dos valores obtidos da expressão diferencial dos

transcritos. Assim, foi aplicada uma função que retornou uma matriz de distância

Euclideana a partir do calculo da matriz de expressão diferencial (Figura 11). Para

garantir contribuição aproximadamente igual de todos os transcritos, estes foram

utilizados em dados transformados de _rlog._

Figura 11 - Mapa de distâncias das amostras em relação a análise da expressão diferencial
do transcriptoma total. “Corrida” remete a origem dos dados de RNA-seq. Corrida 1: RNAseq realizado pelo presente estudo. Corrida 2: dados obtidos de repositório público.

--- end of page=58 ---
## Página 60
D i s c u s s ã o s | **60**

**4.2.7 ANÁLISE DE COMPONENTE PRINCIPAL (PCA) PARA O**

**TRANSCRIPTOMA**

Foi realizada a Análise de Componente Principal para o transcriptoma total,

levando em consideração a origem dos dados das amostras (Figura 12). Para esta

análise, foram mantidos os 3 grupos (melanócitos, melanoma primário e melanoma

metastático) e foi assumido a existencia de dois experimentos (corridas) distintos.

Este outro método de visualização de distancia amostra por amostra é baseado em

método de ordenação em que as amostras são dispersas em duas direções. Foram

considerados os primeiros 500 transcritos com maior variância para construção do

gráfico. Embora tenha havido certa dispersão, houve consenso entre as amostras de

melanoma metastático que permaceram agrupadas (círculos e triangulos verdes).

Figura 12– Análise de componente principal (PCA) para todos os transcritos das
amostras. Cada circulo ou triangulo representa uma amostra. São consideradas as
“corridas” como foram utilizadas para construção de mapa de distancia.

--- end of page=59 ---
## Página 61
D i s c u s s ã o s | **61**

**4.2.8 ANÁLISE DA EXPRESSÃO DIFERENCIAL DE LNCRNAS**

Para cada comparação entre os grupos, foi verificada a quantidade de

lncRNAs diferencialmente expressos encontrados (FIGURA 13). Foram encontrados

as seguintes quantidades de lncRNAs diferencialmente expressos para cada

comparação: MELC x PRIM, apresentaram 84 lncRNAs superexpressos e 21

subexpressos; MELC x MET, com 96 lncRNAs superexpressos e 19 subexpressos;

e MELC x MELN, que apresentaram 110 lncRNAs superexpressos e 52

subexpressos. Para a comparação entre PRIM x MET, não houveram lncRNAs

diferencialmente expressos diante dos critérios de expressão e significancia

utilizados.

**150**
### Superexpresso Subexpresso

**100**

**50**

**0**

_._

Figura 13 **–** Número de lncRNAs superexpressos e subexpressos nas diferentes
comparações realizadas entre amostras de melanocitos e melanoma.

Para fins comparativos entre o transcriptoma total e da fração dos lncRNAs,

foi realizado o calculo da distancia euclideana para os lncRNAs diferencialmente

expressos (Figura 14). Deste modo, foi gerado o mapa abaixo com as distancias

baseadas nos dados de expressão de lncRNAs, similarmente ao apresentado na

Figura 11.

--- end of page=60 ---
## Página 62
D i s c u s s ã o s | **62**

Figura 14 – Mapa de distâncias das amostras em relação a análise da expressão
diferencial de lncRNAs. “Corrida” remete a origem dos dados de RNA-seq. Corrida
1: RNA-seq realizado pelo presente estudo. Corrida 2: dados obtidos de repositório
público

De modo geral, ao analisarmos os lncRNAs diferencialmente expressos,

podemos notar que alguns transcritos aparecem superexpressos/subexpressos mais

de uma vez, mesmo diante das diferentes comparações, tal como é possível

observar na análise dos 30 lncRNAs mais diferencialmente expressos, baseados em

_fold change,_ de cada uma das comparações (TABELAS 9, 10 e 11).

--- end of page=61 ---
## Página 63
D i s c u s s ã o s | **63**

Tabela 9 - Os 30 lncRNAs mais diferencialmente expressos entre MELC x PRIM.
Com _fold change_ - 2 e p _-value_ ajustado < 0.01 para a comparação entre melanócito
e melanoma primário (MELC x PRIM). Os lncRNAs considerados mais
diferencialmente expressos foram escolhidos com base nos valores de _fold change_ .

lncRNAs superexpressos lncRNAs subexpressos

Fold
change

Fold Pvalue Fold Pvalue
ENSEMBL ID ENSEMBL ID
change adj change adj

ENST00000447898.1 8,93 2,54E-11 ENST00000425350.1 -7,34 2,32E-06
ENST00000431094.2 8,90 1,21E-10 ENST00000354432.3 -6,74 4,35E-06
ENST00000552602.1 8,87 1,32E-10 ENST00000498454.1 -6,40 1,48E-03
ENST00000418499.3 7,62 6,04E-09 ENST00000452288.1 -6,20 3,17E-03
ENST00000606343.1 7,26 3,40E-05 ENST00000378726.1 -5,97 1,37E-16
ENST00000483525.1 7,03 5,86E-06 ENST00000558212.1 -5,88 3,52E-04
ENST00000547285.1 6,95 8,90E-06 ENST00000538219.1 -5,58 9,42E-04
ENST00000603265.1 6,82 8,21E-05 ENST00000520082.1 -5,36 1,43E-05
ENST00000607166.1 6,82 1,85E-05 ENST00000474002.1 -5,35 7,22E-03
ENST00000598917.2 6,67 6,91E-06 ENST00000424612.1 -5,35 3,55E-06
ENST00000380970.2 6,58 3,27E-04 ENST00000379053.4 -5,23 2,08E-04
ENST00000608286.1 6,44 8,09E-05 ENST00000478268.1 -5,01 1,42E-03
ENST00000452148.2 6,41 4,51E-04 ENST00000524355.1 -4,93 4,00E-05
ENST00000432361.1 6,37 1,00E-04 ENST00000430683.1 -4,65 7,05E-05
ENST00000550570.1 6,36 1,68E-04 ENST00000569976.1 -4,58 2,48E-03
ENST00000550805.1 6,34 1,65E-04 ENST00000557371.1 -4,38 3,12E-03
ENST00000606790.1 6,30 4,18E-04 ENST00000569999.1 -4,22 5,25E-03
ENST00000436484.1 6,30 7,81E-05 ENST00000607680.1 -2,97 4,96E-05
ENST00000548875.1 5,94 6,49E-04 ENST00000531840.1 -2,82 9,47E-03
ENST00000443766.3 5,88 9,45E-04 ENST00000506052.1 -2,79 7,18E-03
ENST00000495990.1 5,78 5,74E-04 ENST00000566542.1 -2,37 8,67E-03
ENST00000548271.1 5,77 9,15E-04
ENST00000605955.1 5,77 3,82E-03
ENST00000425974.1 5,73 9,94E-05
ENST00000400192.4 5,71 6,81E-05
ENST00000591280.1 5,69 5,89E-03
ENST00000446205.2 5,69 3,94E-04
ENST00000446789.2 5,67 5,17E-03
ENST00000547399.1 5,67 4,29E-03
ENST00000334298.3 5,57 8,59E-03

--- end of page=62 ---
## Página 64
D i s c u s s ã o s | **64**

Tabela 10 **-** Os 30 lncRNAs mais diferencialmente expressos entre MELC x MET.
Com _fold change_ - 2 e p _-value_ ajustado <0.01.para a comparação entre melanócito
e melanoma metastático (MELC x MET). Os lncRNAs considerados mais
diferencialmente expressos foram escolhidos com base nos valores de _foldchange_ .

lncRNAs superexpressos lncRNAs subexpressos

Fold
change

Fold Pvalue Fold Pvalue
ENSEMBL ID ENSEMBL ID
change adj change adj

ENST00000418499.3 7,97 1,54E-10 ENST00000512959.1 -7,47 8,87E-05
ENST00000447898.1 7,91 3,40E-09 ENST00000418335.1 -6,72 4,12E-05
ENST00000552602.1 7,82 1,13E-08 ENST00000354432.3 -5,89 7,28E-06
ENST00000431094.2 7,73 1,46E-08 ENST00000378726.1 -5,78 8,85E-18
ENST00000547285.1 7,23 2,06E-06 ENST00000425350.1 -5,56 3,71E-04
ENST00000483525.1 7,22 1,52E-06 ENST00000558212.1 -4,97 7,93E-04
ENST00000608286.1 6,80 3,42E-05 ENST00000606262.1 -4,90 8,32E-03
ENST00000598917.2 6,74 6,83E-07 ENST00000424612.1 -4,85 7,55E-06
ENST00000550570.1 6,69 3,72E-05 ENST00000379053.4 -4,07 4,24E-03
ENST00000550805.1 6,59 4,30E-05 ENST00000569976.1 -3,86 3,18E-03
ENST00000432361.1 6,52 6,57E-05 ENST00000592870.1 -3,52 2,20E-03
ENST00000442621.1 6,39 2,36E-04 ENST00000591226.1 -2,88 6,35E-03
ENST00000603265.1 6,38 2,36E-04 ENST00000543998.1 -2,81 8,51E-03
ENST00000400755.3 6,34 1,69E-04 ENST00000607047.1 -2,43 7,65E-03
ENST00000425974.1 6,34 3,75E-06 ENST00000566542.1 -2,25 8,78E-03
ENST00000606790.1 6,28 4,36E-04 ENST00000433688.1 -2,22 3,62E-03
ENST00000548271.1 6,24 1,81E-04 ENST00000534386.2 -2,03 2,52E-03
ENST00000607166.1 6,20 9,68E-05 ENST00000301453.3 -1,90 9,15E-03
ENST00000400192.4 6,19 9,27E-06
ENST00000443766.3 6,14 3,99E-04
ENST00000456896.1 6,06 2,07E-03
ENST00000439804.1 6,04 2,29E-03
ENST00000548875.1 6,01 4,25E-04
ENST00000380970.2 5,99 9,63E-04
ENST00000566974.1 5,96 1,77E-03
ENST00000446205.2 5,91 1,64E-04
ENST00000435682.1 5,87 1,98E-03
ENST00000552584.1 5,85 1,45E-03
ENST00000587344.1 5,79 4,94E-03
ENST00000436484.1 5,78 3,01E-04

--- end of page=63 ---
## Página 65
D i s c u s s ã o s | **65**

Com _fold change_ - 2 e p _-value_ ajustado padj<0.01 para a comparação entre
melanócito e melanoma geral (MELC x MELN). Os lncRNAs considerados mais
diferencialmente expressos foram escolhidos com base nos valores de _foldchange_ .

lncRNAs superexpressos lncRNAs subexpressos

Fold
change

Fold Pvalue Fold Pvalue
ENSEMBL ID ENSEMBL ID
change adj change adj

ENST00000447898.1 9,32 1,58E-07 ENST00000512959.1 -8,36 2,87E-06
ENST00000552602.1 9,29 1,93E-07 ENST00000418335.1 -7,66 9,29E-07
ENST00000431094.2 9,22 2,66E-07 ENST00000425350.1 -7,02 1,40E-06
ENST00000418499.3 8,54 5,88E-10 ENST00000569275.1 -6,96 2,58E-09
ENST00000547285.1 8,16 2,86E-05 ENST00000567056.1 -6,56 4,08E-05
ENST00000483525.1 8,15 2,76E-05 ENST00000452288.1 -6,50 2,72E-04
ENST00000603265.1 8,14 4,64E-05 ENST00000354432.3 -6,45 3,35E-08
ENST00000380970.2 7,98 8,20E-05 ENST00000459790.1 -5,95 1,07E-03
ENST00000606790.1 7,85 1,29E-04 ENST00000378726.1 -5,93 1,36E-23
ENST00000334298.3 7,79 1,81E-04 ENST00000526436.1 -5,82 3,75E-03
ENST00000608286.1 7,77 1,31E-04 ENST00000445997.1 -5,75 3,73E-05
ENST00000606343.1 7,77 1,48E-04 ENST00000558212.1 -5,68 3,49E-05
ENST00000550570.1 7,65 1,79E-04 ENST00000424612.1 -5,18 1,06E-07
ENST00000550805.1 7,53 2,52E-04 ENST00000606262.1 -5,01 3,77E-03
ENST00000598917.2 7,50 8,14E-06 ENST00000538219.1 -4,89 5,16E-04
ENST00000432361.1 7,48 3,10E-04 ENST00000580967.1 -4,79 9,73E-06
ENST00000607166.1 7,43 3,30E-04 ENST00000478268.1 -4,77 6,06E-04
ENST00000392227.2 7,19 1,03E-03 ENST00000379053.4 -4,76 2,41E-04
ENST00000443766.3 7,12 9,32E-04 ENST00000437088.1 -4,55 2,42E-03
ENST00000400755.3 7,09 1,00E-03 ENST00000461286.3 -4,40 1,34E-03
ENST00000548271.1 7,00 1,20E-03 ENST00000522158.1 -4,37 6,07E-03
ENST00000548875.1 6,97 1,32E-03 ENST00000569976.1 -4,12 7,22E-04
ENST00000456627.1 6,97 1,97E-03 ENST00000520082.1 -4,10 9,78E-04
ENST00000452148.2 6,93 1,59E-03 ENST00000399760.2 -3,94 9,06E-03
ENST00000436484.1 6,88 5,54E-05 ENST00000418372.1 -3,74 2,94E-03
ENST00000605955.1 6,85 1,52E-03 ENST00000557371.1 -3,72 4,70E-03
ENST00000457339.1 6,68 2,98E-04 ENST00000592368.1 -3,71 9,70E-03
ENST00000425974.1 6,59 1,73E-06 ENST00000442605.1 -3,61 2,94E-03
ENST00000566974.1 6,56 4,54E-03 ENST00000578408.1 -3,44 8,25E-03
ENST00000446205.2 6,51 1,15E-04 ENST00000399096.2 -3,41 3,36E-03

Foram gerados _volcano plots_ (FIGURA 9) para os lncRNAs utilizando o critério

de log2(foldchange)>1 e –log10(p value)<0.05. Deste modo, foram realizadas todas

as possíveis comparações entre os grupos definidos, sendo estas: melanócito e

melanoma geral (MELC x MELN); melanócito e melanoma primário (MELC x PRIM);

melanócito e melanoma metastático (MELC x MET); e melanoma primário e

--- end of page=64 ---
## Página 66
D i s c u s s ã o s | **66**

melanoma metastático (PRIM x MET). Para a comparação PRIM x MET, não

houveram transcritos que atendessem aos critérios de seleção e sua representação

grafica não foi gerada.

Figura 15 – Volcano plots de lncRNAs diferencialmente expressos. Cada ponto em
vermelho representam um transcrito superexpresso e os pontos verdes representam
genes subexpressos. A) Comparação entre MELC x PRIM; B) Comparação entre
MELC x MET; C) Comparação entre MELC x MELN.

Foi gerada a clusterização hierárquica e dendogramas dos lncRNAs

diferencialmente expressos, utilizando a métodologia de distancia Euclideana para

as amostras e correlação de Pearson para os transcritos. Deste modo, utilizando a

função ‘heatmap.2’ no pacote de dados ‘gplots’ (em ambiente de computação

--- end of page=65 ---
## Página 67
D i s c u s s ã o s | **67**

estatística R) foi obtido o _heatmap_ abaixo (FIGURA 16). Nesta figura, cada coluna

representa uma amostra e cada linha corresponde a um lncRNA diferencialmente

expresso _._ As cores do _heatmap_ indicam variações na escala de _row Z-score,_ sendo

que o verde indica menores valores, o preto níveis intermediarios e o vermelho

representa valores mais altos. Foram considerados os criterios de significancia p

ajustado (padj<0.01) e _fold change (fold change>=2)._

Figura 16 – Perfil de expressão dos lncRNAs diferencialmente expressos para as
amostras de melanoma e melanócito. Na imagem, as colunas representams as
amostras e cada linha corresponde a um lncRNAs.

--- end of page=66 ---
## Página 68
D i s c u s s ã o s | **68**

Em seguida, foi realizado o mesmo procedimento de clusterização hierárquica

sob os mesmos parametros, somente para os 30 lncRNAs que foram considerados

mais superexpressos nas comparações entre grupos (Figuras 17, 18 e 19). Para

serem considerados os mais superexpressos, os transcritos foram filtrados em nível

decrescente de _log2FoldChange_ .

Figura 17- Clusterização hierárquica entre MELC vs PRIM a partir dos os 30 lncRNAs
que foram considerados mais superexpressos

--- end of page=67 ---
## Página 69
D i s c u s s ã o s | **69**

Figura 18 - Clusterização hierárquica entre MELC vs MET a partir dos os 30 lncRNAs
que foram considerados mais superexpressos.

Figura 19 - Clusterização hierárquica entre MELC vs MELN a partir dos os 30
lncRNAs que foram considerados mais superexpressos.

--- end of page=68 ---
## Página 70
D i s c u s s ã o s | **70**

**4.2.9 ANÁLISE DE COMPONENTE PRINCIPAL (PCA) DE LNCRNAS**

Foi realizada a PCA somente para os lncRNAs (FIGURA 20), levando em

consideração os parametros já utilizados para o transcriptoma total. Há alteração no

padrão de dispersão das amostras, principalmente pela dispersão mais acentuada

de uma amostra metastática (ponto verde no canto superior esquedo) das demais

amostras que permaneceram agrupadas (triangulos verdes no canto superior

esquerdo). Nesta ocasião, as amostras de melanócitos permaneceram mais

proximas.

Figura 20 – Análise de componente principal (PCA) para os lncRNAs. As amostras
foram mantidas nos grupos de progressão do melanoma e analisadas de acordo com
a sua obtenção. São consideradas como corrida 1 as amostras em que foi realizado
RNA-seq neste estudo, e corrida 2 são dados de amostras obtidas de repositório
público.

--- end of page=69 ---
## Página 71
D i s c u s s ã o s | **71**

**4.2.10 VALIDAÇÃO TÉCNICA POR PCR-SEMIQUANTITATIVA**

Foram selecionados transcritos para realização de PCR semi-quantitativa

(PCR-SQ) e validação dos dados obtidos (FIGURA 19). As sequências dos _primers_

utilizados estão apresentadas na Tabela 2, e a região amplificada além de outras

informações estão no apêndice (Apendice B e C). Os transcritos utilizados para

validação foram: o lncRNA AC017074.2, que possui 561 pb está localizado no

cromossomo 2 e pertence a classe dos _long intergenic RNAs_ (lincRNA); e duas

isoformas do gene SSU72 ( _SSU72 homolog, RNA polymerase II CTD phosphatase_ ),

que está localizado no cromossomo 1, sendo uma isoforma codificante com 1290 pb

(ENST00000291386.3) e outra isoforma que é um lncRNA do tipo _retained_intron_

(ENST00000378726.1), que possui 2238 pb. Como controle endógeno, foi utilizado

- gene TUBB ( _tubulin beta class I_ ), que possui 2670 pb e cuja proteína, em conjunto

com _alpha_ tubulina, são componentes estruturais de microtubulos.

Stain.

--- end of page=70 ---
## Página 72
D i s c u s s ã o s | **72**

**5 DISCUSSÃO**

**5.1 RNA-SEQ**

O advento crescente do NGS e a facilidade de acesso a essa tecnologia,

aliada a custos cada vez menores, permitiu uma revolução nos estudos da variação

genômica humana(SU et al., 2011). Essa nova era proporcionou diversos beneficios

como a diminuição drástica da velocidade de sequenciamento de DNA e novas

aplicações biologicas, mas encontrou também alguns desafios de armazenamento e

análise devido a grande quantidade de geração dedados .

Destas novas abordagens, o sequenciamento de genoma completo é a estratégia

mais abrangente para detecção de variantes genômicas globais, mas, por outro lado,

é caro para amostras grandes e regiões nao codificantes não apresentam boa

resoluçao de sequenciamento, dificultando sua análise e interpretação(BENTLEY,

2006; KU et al., 2014).

Em contraste, o sequenciamento completo de exoma é muito utilizado para

detecção de mutações em doenças mendelianas e mutações somaticas, mas em

contrapartida requer uma etapa de captura e enriquecimento dos exons,

aumentando o custo total da análise . Por não

necessitar de etapas de enriquecimento de exons, o sequenciamento de RNA (RNA

Seq) é uma alternativa potencial ao sequenciamento de exoma por permitir detectar

variações em genes codificantes (mRNA), bem como identificar praticamente todos

os genes transcritos, codificantes ou não, de uma determinada amostra

biológica.

Os dados obtidos do RNA-seq neste estudo se mostraram dentro dos padrões

de qualidade. O primeiro referencial neste sentido foi a integridade do RNA (RIN)

extraido, que nesta análise poderia variar de RIN=10 (RNA intacto) até RIN=<1

(totalmente degradado). Para análises de RNA-seq, a degradação do RNA pode

introduzir uma importante fonte de variação durante a medição a expressão dos

genes . As amostras utilizadas obtiveram RIN>7, como

demonstração de que não houve degradação gradual do RNA pela ausência de

fragmentos pequenos no gráfico de fluorescência . Como

segunda medida, foi analisada a acurácia das _reads_ que foram obtidas pelo

sequenciamento. Os dados das amostras foram verificados através da ferramenta

--- end of page=71 ---
## Página 73
D i s c u s s ã o s | **73**

FASTQC e todas atenderam ao padrão de qualidade consenso utilizado (Q Score >

20). Isto nos permite afirmar que a probabilidade de erro na chamada de bases é de

1/100, padrão aceitavel para este tipo de abordagem (Ewing & Green, 1998; Illumina,

2014).

Diferentemente de outros NGS, para o RNA-seq é mais complicado estimar a

cobertura do genoma devido ao fato dos transcritos serem muito diversos e sua

expressão variar consideravelmente .

Neste ambito, a cobertura do RNA-seq pode estar mais relacionada com a detecção

de tipos de transcritos diferentes . Deste modo, no RNA

seq passa a ser mais importante o tamanho e número das reads, além do número

de replicatas biológicas (Leongamornlert et al., 2014; Ramsköld, Kavak, & Sandberg,

2012; Sims et al., 2014. Illumina, 2014). Neste ponto, os dados deste estudo também

demonstram estar adequados para as análises realizadas, pois foram obtidas mais

de 55 milhões de reads por amostra, mapeamento médio de ~93% de todas as reads

obtidas e pelo menos duas replicatas biológicas por grupo de progressão do

melanoma (UCSC, 2011,

[https://genome.ucsc.edu/ENCODE/protocols/dataStandards/ENCODE_RNAseq_St](https://genome.ucsc.edu/ENCODE/protocols/dataStandards/ENCODE_RNAseq_Standards_V1.0.pdf)

andards_V1.0.pdf, acesso em 11/03/2016).

**5.2 ANÁLISE DE DADOS QUANTITATIVOS DO TRANSCRIPTOMA DE**

**MELANOMA E MELANÓCITOS**

Segundo Copobianco _et al._ (2014), analisar transcriptomas humanos requer a

assimilação de grandes volumes de dados em _pipelines_ computacionais, que são

desenvolvidos para diferentes propósitos, tais como: identificação, quantificação,

anotação, expressão diferencial e predição de transcritos, entre outros

. O fato do genoma eucariotico ser complexo e

pervasivamente transcrito levantou questionamentos sobre a real função destes

RNAs no genoma humano, eque somente após o projeto ENCODE revelou sua

plasticidade e seu papel regularorio no genoma (BERRETTA; MORILLON, 2009;

JACQUIER, 2009; FLINTOFT, 2010). O uso de técnicas de NGS e a análise da

porção não codificadora de proteínas do transcriptoma tem permitido que a pesquisa

e tratamento do câncer experimentem um progresso significativo nos ultimos anos

--- end of page=72 ---
## Página 74
D i s c u s s ã o s | **74**

. Assim, para facilitar a

compreensão dos dados nesteforam realizadas divisões e reagrupamentos, tanto

entre os diferentes tipos de RNAs, quanto para os grupos representativos das fases

do melanoma.

O modelo de divisão clássica das etapas de progressão do câncer, propostas

por Clark (1984), foi mantida para análise das amostras e obtenção do conjunto de

dados . Assim, em determinada etapa deste projeto, ao se tornar

necessária a inclusão de dados de repositório público para permitir a realização de

análises estatísticas do RNA-seq, não foi modificada o modelo de progressão do

melanoma. Deste modo, o maior númerode transcritos que não codificam proteínas

encontrados é concordante com os dados da literatura, que atestam para pequena

(~2%) porção codificante do genoma (LANDER et al., 2001; HUMAN GENOME

SEQUENCING CONSORTIUMINTERNATIONAL, 2004), para a existencia mais

abundante de RNAs não codificantes com função genômica(CONSORTIUM, 2004;

HARROW et al., 2006, 2012; DERRIEN et al., 2012; MUDGE; FRANKISH;

HARROW, 2013) e para a relação entre complexidade do genoma eucariotico com

a maior proporção de DNA genômico não codificante (TAFT; MATTICK, 2003;

SZYMANSKI et al., 2005; TAFT; PHEASANT; MATTICK, 2007; BERRETTA;

MORILLON, 2009).

Como não faziam parte do objetivo deste estudo, os transcritos

pseudo_RNAs, IG_RNAs, TR_RNAs e miscRNAs foram analisados em conjunto

com o grupo de pequenos RNAs (sRNA, do inglês – _small RNAs_ ). O alto número

relativo de pseudo_RNAs (>75% do total) pode ser atribuido a desregulação

genômica provocada pelo estado maligno das células analisadas (POLISENO;

MARRANCI; PANDOLFI, 2015). Isto pode ser analisado pela evidencia biologica de

indução da progressão do câncer encontrada em alguns pseudogenes transcritos,

tal como a ação de _competing endógenous_ RNAs (ceRNAs) que possuem os

pseudogenes PTENP1, KRASP1, OCT4-pg4 e SUMO1P3 .

Além disso, através da superexpressão do pseudogene ATP8A2-Ψ já foi

demonstrado a capacidade de induzir a progressão no câncer de mama,

demonstrando assim uma participação ativa de certos pseudogenes na progressao

tumoral .

--- end of page=73 ---
## Página 75
D i s c u s s ã o s | **75**

A proporção de lncRNAs encontrados é sobrepujante aos outros ncRNAs.

Dentro do grupos de lncRNAs analisados, a maior proporção de transcritos é do tipo

_retained_intron,_ que são definidos como isoformas de genes derivadas de _splicing_

alternativo que contem sequência intrônica

[(http://www.gencodegenes.org/gencode_biotypes.html, acesso em 27/02/2016).](http://www.gencodegenes.org/gencode_biotypes.html)

Segundo o VEGA ( _Vertebrate and Genome Annotation Project_ ), a classificação dos

transcritos do tipo _retained_intron_ é tida como lncRNA e respeita a seguinte ordem

hierárquica: Transcritos processados (que não possuem uma ORF) > Long non

coding RNAs - Retained_intron

[(http://vega.sanger.ac.uk/info/about/gene_and_transcript_types.html,](http://vega.sanger.ac.uk/info/about/gene_and_transcript_types.html) acesso em

02/03/2016). A relevância biologica deste achado é intrigante, uma vez que os introns

representam a maior fração dos RNAs não codificantes em mamíferos e não podem

ser ignorados na pesquisa de transcritos funcionais ou de outros estudos genômicos

. Este fato, contudo, pode ser derivado da escolha do tipo

de preparo de biblioteca de cDNAs, mas requer uma atenção mais detalhada

posteriormente. Além disso, a presença abundante de introns retidos em mamíferos

pode estar relacionado ao estresse e sugere repressão da maquinaria de _splicing_,

mantendo os transcritos retidos no núcleoe sem tradução .

Além disso, já foi identificado em metástase ossea de câncer de próostata

uma variante receptor de androgeno que apresentava retencao parcial de intron, o

que era responsavel por romper o domínio de ligação ao DNA (CHEN; WEISS,

2015). Já foi observado em estudos do transcriptoma de câncer que muitos introns

normalmente removidos não são processados em diversos tipos de câncer

, o que pode explicar a abundância encontrada nas

amostras de melanoma, embora o melanócito também apresente altos valores de

expressão deste tipo de transcrito. Um dos possíveismecanismos de atuação

biologica relacionada a introns retidos, pode estar associado ao aumento do número

de alvos putativos de miRNAs em mRNAs humanos .

Entre os demais lncRNAs, foi observada aproximadamente a mesma

proporção (variando de 12 – 18%) de abundâncias entre lincRNAs e antisense. Os

lincRNAs em conjunto com os antisense são os tipos de lncRNAs mais bem

conhecidose seu envolvimento com regulação gênica aumentaé cada vez mais

desvendado (PINES; INOUYE, 1986; INOUYE, 1988; KHALIL et al., 2009; CABILI et

--- end of page=74 ---
## Página 76
D i s c u s s ã o s | **76**

al., 2011). Entre os lincRNAs, existem alguns que já foram associados a mecanismos

de progressão do câncer, como o linc-RoR ( _long intergenic non-protein coding RNA,_

_regulator of reprogramming_ ), que tem sido associado a indução do processo de

tumorigenese, invasão, EMT, metastase no câncer de mama e diversos outros tipos

de tumor . Já do tipo

antisense, pode ser citado o lncRNAque possui expressão anatomo-especifica do

_cluster Hox_ (semelhantemente ao HOTAIR), conhecido como HOTTIP ( _HOXA distal_

_transcript antisense RNA_ ). O lncRNA HOTTIP está localizado no _cluster_ HoxA, e está

associado ao crescimento e progressão tumoral, inibição da apoptose, prognóstico

ruim, proliferação e migração, sendo assim como o HOTAIR, um importante lncRNA

para o estudo emcâncer(CHENG et al., 2015; DENG et al., 2015; ZHANG et al.,

2015).

**5.3 ANÁLISE DA EXPRESSÃO DO LNCRNA HOTAIR EM MELANOMA**

A expressão do lncRNA HOTAIR já tem sido demonstrada elevada em

tumores primários (e.g. câncer de pancreas, células escamosas da laringe e esofago

e ovario) e tumores metastáticos (e.g. câncer de mama, colorretal, sarcoma e de

pulmão) quando comparados com tecidos adjacentes normais .

Essa associação do HOTAIR com o processo tumoral, prognóstico ruim e metástase

é ampla e já foi relatada em diversos tipos de tumores, incluindo em: câncer de mama

, carcinoma

hepatocelular, câncer de pancreas (KIM

et al., 2013), câncer de pulmão (NAKAGAWA et al., 2013; ZHUANG et al., 2013;

ZHAO et al., 2014), câncer colorretal (KOGO et al., 2011; PÁDUA ALVES et al., 2013;

ZHANG et al., 2014) e também melanoma . Previamente, nosso

grupo já havia demonstrado o papel do HOTAIR no desencadeamento do processo

transição-epitelio-mesenquima (EMT) e aquisição de pluripotência por células

tumorais . Esta abundante informação encontrada na

literatura científica, bem como os dados obtidos previamente por nosso grupo,

serviram como base para realizar a análise da expressão do HOTAIR nas linhagens

de melanócito e melanoma .

--- end of page=75 ---
## Página 77
D i s c u s s ã o s | **77**

Em geral, as linhagens celulares utilizadas para o RNA-seq não apresentaram

padrão de expressão progressivo compativel com a progressão do melanoma para

estágios mais avançados como outros estudos ja demonstraram .

Deste modo, os dados de expressão relativa de HOTAIR não permitiram estabelecer

relação de maior agressividade tumoralcom o maior nível de expressão deste

lncRNA, como observado em outros tipos de câncer (GUPTA et al., 2010; KIM et al.,

2013; ONO et al., 2014; WU et al., 2015). A análise de _count reads_ pelo HTSeq

demonstrou maiores valores para linhagens de melanoma, quando comparadas com

- melanócito. Entretanto, com a introdução dos dados públicos não foi mais possível

determinar um padrão de expressão relativa para o HOTAIR.

A análise quantitativa em tempo real das amostras pela técnica de RT-qPCR

demonstrou concordância com os baixos níveis de abundância relativa de HOTAIR

nas amostras de melanócito e melanoma. Foram utilizadas outras amostras de

melanoma para esta análise, como método comparativo, além das linhagens que

foram utilizadas para o RNA-seq. Em geral, a linhagem celular metastática utilizada

neste trabalho (WM9) e outras também metastáticas(1205 lu, WM1617 e WM852)

apresentaram baixo _fold change_ ( _fold change_ 2 [-ΔΔCt ] =< 5) quando comparadas com

linhagens celulares de melanoma não-metastáticas (WM278, WM1552 e WM902).

Importante ressaltar que esta linhagem metastática (WM9) apresentou baixo _fold_

_change_ ( _fold change_ 2 [-ΔΔCt] =< 2), concordando com os dados de quantificação de sua

expressão relativa, que foram obtidos após o RNA-seq por ferramentas

computacionais diferentes (TABELA 6 e TABELA 7).

Através ainda da RT-qPCR, apenas duas linhagens celulares de melanoma

(WM902 e WM278) apresentaram altos níveis de _fold change_ ( _fold change_ 2 [-ΔΔCt] >=

20). Curiosamente, ambas estas amostras pertencem ao melanoma primário. Este

alto nível de expressão em fases menos tardias do melanoma, aliado ao fato de

nenhuma linhagem metastática ter apresentado alta expressão pode ser um

indicativo de que o HOTAIR não esteja atuando diretamente no processo metastático

neste modelo de progressão do melanoma. Esta consideração não descarta,

contudo, a possibilidade de que o HOTAIR possa estar atuando nos mecanismos

iniciais do processo tumoral. Assim, são necessárias maiores investigações sobre a

atuação do HOTAIR durante as fases iniciais da progressão do melanoma, e para

sua possível associação com processos precoces de malignização de melanócitos.

--- end of page=76 ---
## Página 78
D i s c u s s ã o s | **78**

**5.4 LNCRNAS COMPARTILHADOS E EXCLUSIVOS**

Embora a expressão de lncRNAs seja menos abundante do que mRNAs, elaé

marcada pela alto padrão de especificidade tecidual . A

análise comparativa entre as cinco amostras permitiu encontrar lncRNAs com

expressão exclusiva de cada uma das linhagens celulares utilizadas, bem como

lncRNAs compartilhados entre amostras. Neste sentido, o maior número de lncRNAs

exclusivos pertencem a linhagem de melanoma primário (WM1552). A linhagem

metastática (WM9) apresentou também um alto número de lncRNAs exclusivos. E

ainda, excetuando-se o compartilhamento de todas as amostras, que é maior em

absoluto, o segundo maiornúmero de lncRNAs compartilhados encontra-se entre as

linhagens de melanoma (WM9, WM 902, WM1552 e WM35).

Este alto número de compartilhamento de lncRNAs entre amostras tumorais

pode indicar que,para o processo tumoral, haja alguns destes que sejam comuns e

necessários ao processo de _melanomagenesis_ . Se atualmente os lncRNAs podem

ser utilizados no diagnóstico de tumores e distinção de tecidos normais,a

caracterização destes em estágios precoces do processo tumoral pode revelar

lncRNAs com potencial para biomarcadores de diagnóstico de melanoma precoce

ou outras doenças .

**5.5 EXPRESSÃO DIFERENCIAL DE GENES E TRANSCRITOS**

A expressão diferencial de genes é o mecanismo em que, a partir do mesmo

genoma é possível encontrar diferenças nos níveis de expressão em diferentes

células . Ou seja, em diferentes células estes transcritos podem

estar em mesmas proporções – tais como enzimas envolvidas no metabolismo

celular – ou em diferentes abundâncias – como RNAs que desempenham funções

específicas em determinadas células . Para o estudo de doenças

genéticas multifatoriais, como o câncer, a análise da expressão diferencial (ou

expressão genómica funcional) tornou-se uma das estratégias mais utilizadas para

descobrerta e entendimento do circuito molecular subjacente do câncer (LIANG;

PARDEE, 2003). Contando com isto, foi realizada a expressão diferencial para os

genes e transcritos das amostras de melanócito e melanoma, utilizando-se os dados

--- end of page=77 ---
## Página 79
D i s c u s s ã o s | **79**

de sequenciamento gerados neste trabalho e, para significância estatística(MARIONI

et al., 2008; RAMSKÖLD; KAVAK; SANDBERG, 2012), foram utilizados de outro

estudo que são públicos e podem ser acessados em repositório online

.

Para visualizar as correlações entre padrões de expressão entre a fração

codificante (mRNA) e os lncRNAs, foram inicialmente realizadas uma serie de

análises pautadas no transcriptoma. Assim, através de comparações estatísticas

com e sem o conjunto dos lncRNAs, foi observado o padrão de agrupamento de

amostras, níveis de expressão e outras análises estatísticas.

**5.6 EXPRESSÃO DIFERENCIAL DE LNCRNAS**

Em todas as comparações realizadas, foram encontrados maiores

quantidades de lncRNAscomsuperexpressão nas amostras ( _Fold Change_ >1 e padj

<0.01). Deste total, o maior número de lncRNAs diferencialmente expressos foi

encontrado na comparação MELC x MELN, e a menor abundância foi encontrada na

comparação PRIM x MET. Esta diferença no número de transcritos diferencialmente

expressos mais acentuada na comparação MELC x MELN pode ser atribuída a

evolução e acúmulo de mutações de ganho/ou perda de função decorrentes do

processo tumoral(STECK et al., 1997; SARRAF et al., 1999; VAN OIJEN;

SLOOTWEG, 2000; ZHOU et al., 2014; ZHU et al., 2015).

Assim, ao compararmos o estado biológico normal (melanócitos) com o

estado tumoral (melanoma), é esperado que as alterações genéticas que surgiram

ao longo do processo tumoral tenham impacto também em outros genes,alterando

assim seus níveis de expressão (DEVEREUX; RISINGER; BARRETT, 1999;

DELGADO; LEÓN, 2006; AERTS; COOLS, 2013). Isto leva em consideração o

aspecto complexo das interações genômicas (NEVINS; POTTI, 2007; RASPE;

DECRAENE; BERX, 2012), e o caráter multifatorial do câncer, derivado do acúmulo

de alterações genéticas em tumores (CLARK et al., 1984; MANCIANTI; HERLYN,

1989; LAKHANI et al., 1998).

--- end of page=78 ---
## Página 80
D i s c u s s ã o s | **80**

**5.7 ANÁLISE EXPLORATORIA DE DADOS**

Devido ao grande número de lncRNAs e complexidade das interações

biológicas, a clusterização dos dados é uma técnica exploratória bastante útil para a

análise de dados de expressão . A análise PCA é uma

técnica estatística multivariada exploratória, utilizada para simplificar e facilitar a

compreensão de conjuntos de dados complexos (RAYCHAUDHURI; STUART;

ALTMAN, 2000). Já a clusterização hierárquica de eventos pontuais trata-se de um

método de agrupamento de eventos semelhantes em topologia, morfologia ou em

ambos e fornece uma árvore de grupos que exibem as populações relativas de

eventos semelhantes . A PCA foi realizada para dois tipos

de dados informativos: utilizando todos os transcritose somente para os lncRNAs.

Foi observado que somente as amostras metastáticas permaneceram agrupadas em

todas as análises, enquanto as outras não apresentaram padrão de agrupamento.

Entretanto, somente na PCA dos lncRNAs houve uma relação de maior proximidade

entre as amostras de melanócito.

A análise da clusterização hierárquica (heatmap 1) de todos os lncRNAs

diferencialmente expressos nas amostras apresenta a formação de tres _clusters_ bem

definidos: 1) MELC2 e MECL1; 2) PRIM2, PRIM3, PRIM1 e MET1; e 3) PRIM4,

MET2, MET4, MET3, MET5, MET7 e MET6 (FIGURA 11). Esta clusterização permite

definir que o primeiro _cluster_ apresenta um padrão de expressão totalmente diferente

das demais amostras, demonstrando similaridade acentuada entre os dois

melanócitos utilizados. No segundo _cluster_, há prevalência quase completa de

melanoma primaria e, no terceiro _cluster,_ as linhagens metastáticas que

praticamente prevalecem. Esses dados do _heatmap_ de lncRNAs com o agrupamento

quase perfeito das amostras mantém o sentido biológico da progressao do

melanoma e diferenciação dos grupos. Sobretudo, a presenca de uma amostra

primaria no _cluster_ metastático e de uma amostra metastática no _cluster_ primário

demonstra um papel ambíguo de ambos os grupos. Esta ambiguidade pode ser o

relacionada ao estabelecimento da progressão do melanoma. Enquanto uma

amostra primária aparenta estar mais proxima de ser classificada como metastática,

outra amostra do grupo metastático ainda apresenta padrões que a correlacionam

ao _cluster_ de melanoma primário.

--- end of page=79 ---
## Página 81
D i s c u s s ã o s | **81**

**5.8 SELEÇÃO DE LNCRNAS DIFERENCIALMENTE EXPRESSOS PARA**

**ESTUDOS FUNCIONAIS**

A partir dos lncRNAs diferencialmente expressos, foram selecionados 6

superexpressos e 6 subexpressos de cada um dos 3 grupos comparativos _._ Foram

mantidos os lncRNAs consensos e filtrados os transcritos do tipo _retained_intron._ Ao

todo, foram escolhidos 9 lncRNAs que foram separados em um único grupo e

avaliados _in silico_ quanto as suas propriedades e potencial de interação com outras

moléculas regulatórias.

Inicialmente, foi analisada a capacidade de interação de cada um dos

lncRNAs com proteínas, utilizando a ferramenta de investigação funcional lncRNAtor

[(http://lncrnator.ewha.ac.kr/)](http://lncrnator.ewha.ac.kr/) . Esta ferramenta permite, dentre outras análises,

identificar proteínas que se ligam a lncRNAs, podendo assim ser bastante informativa

das funções desempenhadas por estes lncRNAs .Esta plataforma

de análise utiliza os dados de CLIP-Seq, RIP-Seq e PAR-CLIP, provenientes do GEO

and modENCODED . Assim, nesta análise foram identificados 15

proteínas ligantes de lncRNAs que foram avaliadas em relação a seus diferentes

grupos funcionais. As proteínas foram analisadas via Uniprot Keywords

[(http://www.uniprot.org/keywords/), cuja indexação de proteínas recebe uma marca](http://www.uniprot.org/keywords/)

(tag), e pemitem recuperar facilmente uma categoria, que neste caso foram: função

molecular, processo biológico e tipo de ligação (THE UNIPROT CONSORTIUM,

2014). O fato de proteínas se ligarem a RNA pode ser indicativo de formação de

complexos funcionais .

Deste modo, foram selecionados 4 lncRNAs baseados na interação proteína

lncRNA que estes apresentaram, bem comoem dados da literatura científica. Para

isto, foram priorizados as proteinais que se relacionam aos processos

conhecidamente associados a carcinogenese. Assim, os lncRNAs escolhidos são:

LINC01212, CTD-2314B22.3, RP11-284F21.9 e AL589743.1. Estes lncRNAs são

candidatos a ensaios funcionais para identificação de seu papel em processos

biológicos envolvidos na tumorigenese, em estudos que poderão se desenvolver a

partir deste trabalho.

É interessante observar que, dentre estes lncRNAs diferencialmente

expressos que foram selecionados, o LINC01212 foi recentemente apresentado

como um importante lncRNAassociado ao melanoma maligno .

--- end of page=80 ---
## Página 82
D i s c u s s ã o s | **82**

Mais do que isso: o LINC01212, (ou SAMMSON - do inglês, _Survival Associated_

_Mitochondrial Melanoma Specific Oncogenic Non-coding RNA_ ) é ativado pelo fator

de transcrição SOX10 (especifico de melanoma), possui expressão detectavel em

mais de 90% dos melanomas malignos e interage fisicamente com a proteína p32 –

que regula o metabolismo tumoral pela oxidação fosforilativa .

--- end of page=81 ---
## Página 83
C o n c l u s õ e s | **83**

**6 CONCLUSÕES**

Foi possível identificar, selecionar e quantificar os diferentes tipos de lncRNAs

do transcriptoma das amostras de melanócito e de cada fase da progressão do

melanoma.Também foi possível verificar que a maior fração de RNA não codificante

do transcriptoma é composta por lncRNAs. Além disso, foi verificado que existe uma

grande quantidade de lncRNAs compartilhados e exclusivos entre as amostras, e

que o maior compartilhamento de lncRNAs é realizado por amostras de melanoma.

Foi verificado também que os perfis transcricionais dos grupos de progressão do

melanoma são muito proximos em relação a expressão de lncRNAs

Nenhuma das linhagens celulares metastáticas apresentou altos níveis de

expressão de HOTAIR, o qual pudesse ser correlacionado com os grupos de

progressão do melanoma. Não houve também expressão diferencial de HOTAIR nas

linhagens celulares, o que pode ser um indicativo de que este transcrito não esteja

atuando diretamente no processo tumoral deste modelo de progressão do

melanoma, ou ainda, esteja atuando indiretamente e mais brandamente. Estes

dados foram validados por RT-qPCR.

Existem diversos lncRNAs diferencialmente expressos, e destes foram

selecionados transcritos com potencial para estudos funcionais. Estes então foram

submetidos a análise de interação proteína-RNA e apresentaram uma serie de

interações _in silico_ com proteínas ligantes de RNA. Esta interação pode ser um forte

preditor de funcão biologica e os lncRNAs serão submetidos à outras análises para

melhor caracterização funcional no futuro.

--- end of page=82 ---
## Página 84
B i b l i o g r a f i a | **84**
