# 0199_Utilização_de_medicamentos_biológicos_biossimilares_e_originadores_na_artrite_reumatoide_no_Brasil_c

## Página 1

# **Utilização de Medicamentos Biológicos Biossimilares e Originadores na** **Artrite Reumatoide no Brasil: construção de base relacional e análise de** **persistência de uso**

ROBERTO EDUARDO SCHNEIDERS

Orientador: Prof. Dr. SOTERO SERRATE MENGUE

Porto Alegre, agosto de 2025

--- end of page=0 ---
## Página 2

# **Utilização de Medicamentos Biológicos Biossimilares e Originadores na** **Artrite Reumatoide no Brasil: construção de base relacional e análise de** **persistência de uso**

ROBERTO EDUARDO SCHNEIDERS

**Orientador: Prof.Dr. Sotero Serrate Mengue**

Tese apresentada ao Programa de Pós-Graduação

em Epidemiologia da Faculdade de Medicina da

Universidade Federal do Rio Grande do Sul como

requisito parcial para a obtenção do título de doutor

em Epidemiologia.

Porto Alegre, Brasil.

--- end of page=1 ---
## Página 3

--- end of page=2 ---
## Página 4
ROBERTO EDUARDO SCHNEIDERS

# Utilização de Medicamentos Biológicos Biossimilares e Originadores na Artrite Reumatoide no Brasil: construção de base relacional e análise de persistência de uso

Tese apresentada ao Programa de Pós-Graduação em Epidemiologia da Universidade Federal

do Rio Grande do Sul como requisito parcial para a obtenção do título de doutor em

Epidemiologia

Aprovado em: 27 de agosto de 2025.

BANCA EXAMINADORA

__________________________________________

Prof. Dr. Ivan Ricardo Zimmermann

Universidade de Brasília

__________________________________________

Profa Draa Mareni Rocha Farias
Universidade Federal de Santa Catarina

__________________________________________

Profa Draa Tatiane da Silva Dal Pizzol
Universidade Federal do Rio Grande do Sul

--- end of page=3 ---
## Página 5
_A vida não se trata do que o mundo lhe reserva,_

_mas do que você traz ao mundo._

--- end of page=4 ---
## Página 6
**AGRADECIMENTOS**

Agradeço, primeiramente, à minha família, base de tudo o que sou e do que me

tornei. Ao meu **avô,** **prof. Osvaldo Geib**, cuja trajetória me inspirou a nunca cessar o

aprendizado. Ao meu **pai Derli** ( _in memoriam_ ), que mostrou que o verdadeiro conhecimento

nasce também da experiência, da vivência e da sabedoria que não cabe apenas nos livros. À

minha **mãe Astrid**, minha primeira professora, que me ajudou a compreender o. À minha

**irmã Aline** ( _in memoriam_ ), cuja presença espiritual permanece comigo.

À minha **esposa Charleni**, meu porto seguro, pelo incentivo constante e serenidade

que sustentaram esta jornada. Ao meu **filho Lucas**, que precisou aprender a lidar com as

ausências do pai durante esta caminhada e que, justamente por isso, torna-se, todos os dias,

minha maior fonte de inspiração e propósito.

Sou profundamente grato ao meu orientador, **Prof. Sotero**, pela generosidade

intelectual e pelo aprendizado que extrapola esta tese, ensinando-me modos estruturados de

analisar a vida profissional e pessoal. São ensinamentos que ultrapassam as páginas desta tese

e que levo comigo como parte do que sou e do que produzo.

Registro igualmente meu agradecimento ao **Programa de Pós-Graduação em**

**Epidemiologia (PPGEpi)** pela compreensão diante dos desafios profissionais vividos durante

este período — da pandemia de COVID-19 à reestruturação do CEAF no Ministério da Saúde

- e por permitir conciliar, na medida do possível, as responsabilidades acadêmicas e

institucionais.

Agradeço também aos membros da banca, **prof. Ivan, Mareni e Tatiane**, pela

leitura atenta, pelas contribuições e pela generosidade em compartilhar seu tempo e

experiência.

Agradeço, ainda, aos amigos que caminharam ao meu lado nesta jornada e que, de

diferentes formas, ofereceram apoio, leveza e parceria, em especial, a **Andreia Fontanella,**

**Gabriela Bandeira e Agnes Gossenheimer** . A convivência de vocês fez diferença nos dias

mais desafiadores.

A todos vocês, meu sincero muito obrigado. Esta conquista também lhes pertence.

--- end of page=5 ---
## Página 7
**SUMÁRIO**

1. INTRODUÇÃO ........................................................................................................... 14

2. REVISÃO DE LITERATURA .................................................................................... 18

2.1 Artrite Reumatoide ................................................................................................... 18

2.1.1 Tratamento da Artrite Reumatoide ........................................................................... 21

2.2 Componente Especializado da Assistência Farmacêutica ........................................ 25

2.3 Medicamentos Biológicos e biossimilares ............................................................... 30

2.3.1 Conceito ................................................................................................................... 30

2.3.2 Intercambialidade ..................................................................................................... 32

2.3.3 Disponibilidade de biossimilares para AR no SUS .................................................. 34

2.4 Adesão a medicamentos ........................................................................................... 38

2.5 Aspectos conceituais e desafios da pesquisa farmacoepidemiológica ..................... 44

3. OBJETIVOS ................................................................................................................. 48

3.1 Objetivo Geral .......................................................................................................... 48

3.2 Objetivos Específicos ............................................................................................... 48

4. PERCURSO METODOLÓGICO ................................................................................ 49

5. REFERÊNCIAS BIBLIOGRÁFICAS ......................................................................... 63

6. ARTIGO 1 .................................................................................................................... 73

7. ARTIGO 2 .................................................................................................................... 97

8. CONCLUSÕES E CONSIDERAÇÕES FINAIS ...................................................... 133

APÊNDICE 1: Principais sintaxes do SPSS para construção do Artigo 1 ............................. 143

APÊNDICE 2: Sintaxe no R para construção do Artigo 2 ..................................................... 185

--- end of page=6 ---
## Página 8
**ABREVIATURAS E SIGLAS**

ANVISA Agência Nacional de Vigilância Sanitária

APAC Autorização de Procedimentos Ambulatoriais

APAC-M APAC-Medicamentos

AR Artrite Reumatoide

ATC _Anatomical Therapeutic Chemical_

BEM-SUS Base de Dados para Estudos de Utilização de Medicamentos do SUS

CEAF Componente Especializado da Assistência Farmacêutica

CID-10 10a Revisão da Classificação Estatística Internacional de Doenças e

Problemas Relacionados à Saúde

CNES Cadastro Nacional de Estabelecimentos de Saúde

CNS Cartão Nacional de Saúde

DATASUS Departamento de Informação e Informática do Sistema Único de Saúde

DP Desvio Padrão

EUM Estudos de Utilização de Medicamentos

HR _Hazard Ratios_ (Razão de Risco)

IC95% Intervalos de Confiança de 95%

IIQ Intervalo Interquartil

IL-1 Interleucina-1

IL-6 Interleucina-6

LME Laudo de Solicitação de Medicamentos do CEAF

MMCD Medicamentos Modificadores do Curso da Doença

MPR _Medication Possession Ratio_

MS Ministério da Saúde

OMS Organização Mundial da Saúde

PA Produção Ambulatorial

PCDT Protocolos Clínicos e Diretrizes Terapêuticas

PDC _Proportion of Days Covered_

PDP Parcerias para o Desenvolvimento Produtivo

RDC Resolução da Diretoria Colegiada

SES Secretaria Estadual de Saúde

--- end of page=7 ---
## Página 9
SIA-SUS Sistema de Informações Ambulatoriais do SUS

SIH-SUS Sistema de Informações Hospitalares

SPSS _Statistical Package for the Social Sciences_

SUS Sistema Único de Saúde

TNF-α Fator de Necrose Tumoral Alfa

--- end of page=8 ---
## Página 10
**RESUMO**

A introdução de medicamentos biossimilares para artrite reumatoide (AR) no

Sistema Único de Saúde (SUS) busca ampliar o acesso e a sustentabilidade do sistema,

oferecendo eficácia e segurança comparáveis aos originadores, a menor custo. No entanto, a

adoção plena de medicamentos biossimilares enfrenta barreiras, como a escassez de dados

nacionais em condições reais, incertezas de prescritores e pacientes e limitações no acesso a

bases públicas. Diante deste cenário, a presente Tese teve o duplo objetivo de, primeiramente,

desenvolver um percurso metodológico inovador para a criação de uma base de dados relacional

para estudos de utilização de medicamentos no SUS e, a partir dela, analisar e comparar a adesão

e a persistência de uso entre medicamentos biológicos originadores e biossimilares para AR no

SUS. Para a construção da base, foram integrados e tratados 5.991 arquivos públicos do Sistema

de Informações Ambulatoriais do SUS (SIA-SUS), de 2013 a 2022, superando as limitações de

fragmentação e ausência de variáveis nos sistemas originais. O relacionamento determinístico

dos dados de Produção Ambulatorial e APAC-Medicamentos resultou em uma base robusta,

demonstrando a viabilidade e a importância de integrar diferentes fontes de dados para estudos

de utilização de medicamentos no Brasil. A partir desta base, realizou-se um estudo de coorte

retrospectivo com pacientes adultos com diagnóstico de AR, iniciando o tratamento com

adalimumabe, etanercepte ou infliximabe. As coortes foram definidas a partir da data de

introdução de cada biossimilar, excluindo-se usuários prévios de outros anti-TNF. A

persistência foi avaliada pela curva de sobrevida de Kaplan-Meier (descontinuação = falha de

retirada por três meses) e a adesão pela Taxa de Posse de Medicação (MPR ≥ 80%). Os

resultados revelaram um desempenho misto entre as moléculas e uma baixa adesão em longo

prazo. O infliximabe demonstrou a melhor performance, com taxas de adesão em 24 meses

superiores a 58% para originador e biossimilar. Em contraste, a adesão ao etanercepte foi de

apenas 5,9% (originador) e 15,4% (biossimilar), embora o biossimilar tenha apresentado

persistência consistentemente superior. Em contraste, o adalimumabe apresentou persistência

superior ao originador em 12 meses, porém com uma queda drástica da adesão do originador e

biossimilares em 24 meses (adesão entre 2,9% e 10,0%). Espera-se que os achados deste estudo

forneçam evidências robustas para subsidiar decisões clínicas e políticas de saúde, otimizando

- manejo da AR e fortalecendo a farmacoepidemiologia no país.

--- end of page=9 ---
## Página 11
Palavras-chave: Sistemas de Informação em Saúde, Uso de Medicamentos, Adesão

ao Medicamento, Medicamentos Biossimilares, Artrite Reumatoide, Farmacoepidemiologia.

--- end of page=10 ---
## Página 12
**ABSTRACT**

The introduction of biosimilar medicines for rheumatoid arthritis (RA) into the Brazilian

Unified Health System (SUS) seeks to expand access and promote sustainability, offering

comparable efficacy and safety to originators at a lower cost. However, full adoption still faces

barriers, including the scarcity of national real-world data, uncertainties among prescribers and

patients, and limitations in accessing public databases. In this context, the present thesis has a

dual objective: first, to develop an innovative methodological framework for creating a

relational database for drug utilization studies within SUS, and second, to analyze and compare

adherence and persistence between originator and biosimilar biologics for RA in the SUS. To

construct the database, 5,991 public files from the SUS Outpatient Information System (SIA

SUS), covering the period from 2013 to 2022, were integrated and processed, overcoming

fragmentation and missing variables in the original systems. The deterministic linkage of

Outpatient Production and APAC-medications data resulted in a robust database, demonstrating

the feasibility and importance of integrating different data sources for drug utilization studies in

Brazil. Based on this database, a retrospective cohort study was conducted, including adult

patients diagnosed with RA who initiated treatment with adalimumab, etanercept, or infliximab.

Cohorts were defined according to the introduction date of each biosimilar, excluding

individuals who had previously used other anti-TNF agents. Persistence was assessed using

Kaplan-Meier survival curves (discontinuation = failure to refill for three months), while

adherence was measured by the Medication Possession Ratio (MPR ≥ 80%). The results

revealed mixed performance across molecules and generally low long-term adherence.

Infliximab showed the best outcomes, with adherence rates at 24 months exceeding 58% for

both originator and biosimilar. In contrast, adherence for etanercept was only 5.9% (originator)

and 15.4% (biosimilar), although the biosimilar demonstrated consistently higher persistence.

In contrast, the originator adalimumab showed superior persistence at 12 months; however, a

--- end of page=11 ---
## Página 13
sharp decline was observed for all its formulations at 24 months (adherence between 2.9% and

10.0%). These findings are expected to provide robust evidence to support clinical and policy

decision-making, optimize RA management, and strengthen pharmacoepidemiological research

in Brazil.

Key Words: Health Information Systems; Drug Utilization; Medication Adherence;

Biosimilar Pharmaceuticals; Arthritis, Rheumatoid; Pharmacoepidemiology

--- end of page=12 ---
## Página 14
APRESENTAÇÃO

Este trabalho consiste na tese de doutorado intitulada “Utilização de Medicamentos

Biológicos Biossimilares e Originadores na Artrite Reumatoide no Brasil: construção de base

relacional e análise de persistência de uso e de troca de tratamento”, apresentada ao Programa

de Pós-Graduação em Epidemiologia da Universidade Federal do Rio Grande do Sul, em 27 de

agosto de 2025. O trabalho é apresentado em três partes, na ordem que segue:

1. Introdução e Revisão da Literatura;

2. Objetivos e Percurso metodológico;

3. Artigo 1 - Base Relacional para Estudos de Utilização de Medicamentos (EUM) no

Brasil: Análise e Integração de Dados Ambulatoriais. _Submetido à Revista Ciência e_

_Saúde Coletiva e aprovado. Encontra-se no prelo;_

4. Artigo 2 – Persistência e adesão aos medicamentos biológicos e biossimilares para

artrite reumatoide no SUS brasileiro: estudo de coorte baseado em dados

administrativos. A ser submetido para a Revista _Frontiers in Public Health;_

5. Conclusões e Considerações Finais.

--- end of page=13 ---
## Página 15
## **1. INTRODUÇÃO**

A AR é uma doença inflamatória crônica autoimune que afeta cerca de 0,45% a 1%

da população mundial, com prevalência semelhante no Brasil. Caracterizada por inflamação

persistente e simétrica das articulações sinoviais, a AR pode levar à destruição progressiva da

cartilagem e do osso subjacente, resultando em dor intensa, limitação funcional e incapacidade

. No Brasil,

os gastos federais com medicamentos para AR são elevados, com destaque para os

medicamentos biológicos, que representaram mais de R$ 1,5 bilhão entre 2012 e 2017 (Mega;

Silva, 2023).

O tratamento da AR evoluiu significativamente nas últimas décadas, passando de

abordagens sintomáticas para estratégias terapêuticas dirigidas a alvos imunológicos

específicos. Os medicamentos modificadores do curso da doença (MMCD), tanto sintéticos

quanto biológicos, desempenham um papel central na gestão da doença. Entre eles, os MMCD

biológicos introduzidos no início dos anos 2000 representam um marco no manejo da AR ao

atuar diretamente sobre alvos imunológicos específicos. No entanto, o alto custo desses

medicamentos representa um desafio para a sustentabilidade dos sistemas de saúde,

especialmente no contexto do SUS (Oliveira et al, 2023; Neto; Souza; Andrade, 2022; Brasil,

2021).

Neste cenário, os medicamentos biossimilares surgem como uma alternativa que

aumenta a sustentabilidade do sistema. Essa categoria de medicamentos replica a eficácia e

segurança dos biológicos originadores a um custo inferior. No Brasil, os biossimilares para AR

começaram a ser disponibilizados no SUS em 2019 e estão padronizados no âmbito do

Componente Especializado da Assistência Farmacêutica (CEAF) .

Apesar das vantagens econômicas, o uso racional desses medicamentos exige atenção

--- end of page=14 ---
## Página 16
regulatória e vigilância pós-comercialização para garantir sua eficácia e segurança (Guerra;

Silva; Carnut, 2023; Gomes et al, 2016).

Embora os biossimilares representem uma oportunidade significativa para ampliar

- acesso ao tratamento da AR no Brasil, estudos sobre sua utilização permanecem escassos

. Em particular, há uma carência de dados relacionados à

persistência de uso desses medicamentos e às taxas de troca ( _switch_ ) entre biológicos

originadores e biossimilares. A persistência terapêutica é fundamental para o sucesso do

tratamento da AR, pois interrupções ou trocas frequentes podem comprometer os resultados

clínicos. Além disso, fatores como barreiras regionais de acesso, indisponibilidade de

medicamentos e o efeito nocebo podem influenciar negativamente a adesão ao tratamento

.

Neste aspecto, a farmacoepidemiologia oferece ferramentas valiosas para investigar

a utilização de biossimilares em condições reais de vida (Zureik; Cuenot; Begaud, 2023; Moore;

Blin; Droz, 2019; Montastruc et al; 2019). Diante desse panorama, esta tese propõe analisar a

adesão ao tratamento com medicamentos biossimilares para AR no Brasil, comparando-a com

a de originadores, e investigar os padrões de persistência e troca terapêutica no SUS.

Para alcance desse objetivo, foi necessário a busca de dados que possuíssem as

informações necessárias. No Brasil, as bases de dados do SUS representam uma fonte rica de

informações para este estudo, considerando seu amplo alcance territorial, cobertura universal e

caráter longitudinal . Entretanto, a utilização dessas bases em

pesquisas farmacoepidemiológicas enfrenta importantes barreiras estruturais e técnicas, como

a fragmentação dos sistemas, ausência de identificadores únicos entre os bancos de dados,

campos incompletos, codificação inconsistente de medicamentos e eventos adversos, e

subnotificação das informações clínicas .

A construção de uma base relacional que permita analisar a persistência de uso e as

--- end of page=15 ---
## Página 17
trocas terapêuticas é essencial para preencher essas lacunas. Tal abordagem fornece resultados

importantes sobre os padrões de utilização dos biossimilares no Brasil, além de identificar

barreiras que comprometem sua implementação eficaz. Também há carência de informações

sobre o perfil de pacientes que utilizam biossimilares no Brasil, bem como sobre os padrões de

troca entre originadores e biossimilares e seus possíveis impactos na adesão ao tratamento, que

podem ser melhor compreendidos a partir da utilização dessa base(Kim; Gavura, 2024; Kumar

et al, 2024; Leache, 2022; Barbier et al, 2020; Trifirò et al, 2018). Assim, foi necessário

construir um percurso metodológico que permitiu analisar estudos de utilização de

medicamentos no SUS a partir de dados públicos, superando as limitações das bases de dados

existentes e estabelecendo parâmetros para futuras investigações farmacoepidemiológicas no

país. Esse esforço metodológico representa, por si só, uma contribuição relevante para o campo

da farmacoepidemiologia no Brasil, possibilitando a geração de evidências que podem orientar

decisões clínicas, regulatórias e de gestão relacionadas à utilização de biossimilares no SUS.

Além do mais, estudos indicam que reumatologistas brasileiros demonstram maior

relutância em prescrever biossimilares quando comparados a profissionais de outros países. As

justificativas mais frequentes incluem a ausência de dados locais de mundo real, falta de

familiaridade com os dados de segurança e eficácia, preocupações com imunogenicidade e

receio de aumento da atividade da doença em pacientes já estabilizados com biológicos

originadores . Do lado dos pacientes, observa-se relutância em trocar o

medicamento originador pelo biossimilar, especialmente quando a substituição é motivada por

razões não clínicas . O efeito nocebo - fenômeno

pelo qual expectativas negativas influenciam os resultados do tratamento - também constitui

uma barreira significativa à adoção de biossimilares .

Desta forma, este estudo busca contribuir para o entendimento do impacto dos

biossimilares na prática clínica brasileira por meio da análise da persistência terapêutica e das

--- end of page=16 ---
## Página 18
trocas entre medicamentos biológicos originadores e biossimilares. Ao abordar essas questões

críticas, espera-se fornecer evidências que orientem decisões clínicas e políticas públicas mais

eficazes e sustentáveis no manejo da AR no Brasil.

--- end of page=17 ---
## Página 19
## **2. REVISÃO DE LITERATURA**

**2.1** **Artrite Reumatoide**

A AR é uma doença inflamatória crônica autoimune de natureza sistêmica, de

etiologia ainda desconhecida, caracterizada por inflamação persistente e simétrica das

articulações sinoviais, o que leva à destruição progressiva e irreversível da cartilagem e do

osso subjacente. Pacientes com AR frequentemente apresentam sintomas debilitantes, como

dor articular intensa, edema articular, rigidez matinal prolongada e progressiva limitação

funcional .

A destruição progressiva das articulações leva à redução da mobilidade e da

autonomia, resultando, em muitos casos, na incapacidade para o trabalho ou na realização de

atividades cotidianas. Estudo realizado por Oliveira Júnior et al (2015) de pacientes com AR e

pior funcionalidade basal, mas acesso ao tratamento público no Brasil, apresentaram maiores

ganhos na qualidade de vida após o início do tratamento com medicamentos biológicos, o que

evidencia a importância da intervenção oportuna.

Além do comprometimento articular, a AR está associada a manifestações extra

articulares, incluindo doença cardiovascular precoce, fibrose pulmonar e osteoporose —

condições que elevam a morbidade e aumentam a utilização dos serviços de saúde (Brasil,

2021). Essas manifestações reforçam a necessidade de abordagens terapêuticas integradas e

oportunas (Wu, 2022).

Embora sua causa exata seja desconhecida, acredita-se que a manifestação da doença

resulte da interação entre predisposição genética (principalmente a presença de alelos HLA

--- end of page=18 ---
## Página 20
DR4 e HLA-DR1) e fatores ambientais, como o tabagismo. Esses aspectos etiológicos e clínicos

são aprofundados pela análise de seus mecanismos fisiopatológicos (Neto; Souza; Andrade,

2022).

O processo fisiopatológico central da AR envolve a ativação desregulada de células

T CD4+, macrófagos e células B, que promovem a produção exacerbada de citocinas pró

inflamatórias como o fator de necrose tumoral alfa (TNF-α), interleucina-1 (IL-1) e

interleucina-6 (IL-6). Tais citocinas desencadeiam um processo inflamatório crônico, que por

sua vez culmina em hiperplasia do tecido sinovial, o qual afeta diretamente as cartilagens e os

ossos. Estudos mais recentes também demonstraram o papel da citrulinização de proteínas

mediada por enzimas do tipo peptidil arginina deiminase. A compreensão desses mecanismos

contribuiu significativamente para a evolução das opções terapêuticas direcionadas (Neto;

Souza; Andrade, 2022; Brasil, 2021).

O reconhecimento desses mecanismos imunológicos na manifestação da AR

contribuiu não apenas para a ampliação do conhecimento sobre a fisiopatologia da AR, mas

também impulsionou o desenvolvimento de terapias-alvo inovadoras. Esses agentes biológicos,

desenhados para interferir especificamente nas vias patogênicas que sustentam a doença,

ofereceram perspectivas promissoras nos desfechos clínicos e na qualidade de vida de

indivíduos acometidos por essa condição. Tais avanços terapêuticos se tornaram especialmente

relevantes diante do impacto sistêmico e socioeconômico da doença (Gao; Zhang; Liu, 2024;

Ding, 2023; Neto; Souza; Andrade, 2022).

Regiões com maior densidade de reumatologistas tendem a oferecer melhor acesso

ao diagnóstico precoce e a terapias de maior complexidade, incluindo os medicamentos

biológicos. Em municípios com mais de 500 mil habitantes, observou-se maior proporção de

pacientes tratados com biofármacos, além de taxas superiores de adesão aos regimes

terapêuticos . Contudo, a escassez de dados epidemiológicos atualizados

--- end of page=19 ---
## Página 21
em áreas remotas e menos urbanizadas limita a generalização dessas estimativas e impõe

desafios relevantes ao planejamento e na implementação eficiente de políticas públicas de

saúde.

A AR afeta aproximadamente 0,5% a 1% da população mundial, sendo as maiores

taxas de prevalência observadas em países da América do Norte e da Europa Ocidental. Trata

se de uma condição que acomete predominantemente mulheres, com uma razão mulher-homem

estimada entre 2:1 e 3:1 e cuja incidência atinge seu pico entre a terceira e a quinta décadas de

vida . No Brasil, foi encontrada uma prevalência de

0,46% da população . Dados provenientes do SUS indicam que a maioria dos

pacientes tratados na rede pública é composta por mulheres com mais de 50 anos de idade,

perfil semelhante aos dados encontrados em outros países . Entretanto, a escassez

de unidades especializadas em reumatologia, a baixa disponibilidade de profissionais, e

problemas como transporte inadequado são fatores que afetam diretamente a precisão de tais

dados .

O impacto econômico direto da AR no Brasil é expressivo. Estudo de custo-análise

envolvendo 103 pacientes com AR grave atendidos por meio do CEAF em Florianópolis, em

2008, encontrou um custo direto médico total de R$ 2.045.596,55/ano, correspondendo a R$

19.860,16 por paciente/ano. Do custo total, 90,8% foram para despesas com medicamentos,

sendo que 79,3% dos custos com medicamentos ocorreram pelo setor público (Buendgens et

al, 2013).

Gastos federais com medicamentos para AR entre 2008 e 2009 somaram mais de R$

500 milhões, dos quais 88% se referem aos medicamentos biológicos . Entre

2012 e 2017, os gastos federais com MMCD de origem biológica para AR ultrapassaram R$

1,5 bilhão, concentrando-se majoritariamente na aquisição de agentes anti-TNF, como

adalimumabe e etanercepte . Dados mais recentes indicam que os gastos

--- end of page=20 ---
## Página 22
com medicamentos biológicos continuam representando um impacto financeiro relevante: entre

2017 e 2021, as despesas atingiram R$ 1,2 bilhão . Esses gastos evidenciam

a pressão exercida sobre o orçamento público e reforça a necessidade de adoção de

medicamentos eficientes, como os biossimilares. Nesse contexto, as decisões terapêuticas

devem ser orientadas tanto por critérios clínicos quanto econômicos.

Para além dos custos diretos, a AR impõe um ônus indireto substancial, incluindo

absenteísmo, aposentadoria precoce e perda de produtividade laboral. Um estudo de

modelagem estimou que a ampliação do acesso a medicamentos biológicos no Brasil poderia

gerar economias sociais de longo prazo, ao mitigar esses encargos indiretos .

Dessa forma, a justificativa econômica para a ampliação do acesso a terapias eficazes deve

considerar não apenas o custo dos fármacos, mas também uma perspectiva mais ampla de saúde

pública voltada à sustentabilidade do sistema.

**2.1.1** **Tratamento da Artrite Reumatoide**

O tratamento da AR evoluiu de forma significativa nas últimas décadas, passando

de abordagens sintomáticas para estratégias terapêuticas dirigidas a alvos imunológicos

específicos. Atualmente, o padrão-ouro para o manejo da doença em fase inicial é a estratégia

conhecida como "tratamento por alvo" _(treat-to-target_ ), que consiste na avaliação periódica da

atividade da doença e no ajuste contínuo do regime terapêutico com o objetivo de alcançar

remissão ou baixa atividade .

Essa abordagem tem como fundamento o uso racional e escalonado de MMCD sintéticos e

biológicos.

--- end of page=21 ---
## Página 23
As diretrizes de tratamento medicamentoso no âmbito do SUS preconiza o

escalonamento em três etapas, as quais são consonantes com outras diretrizes internacionais

. A primeira etapa envolve o uso de MMCD sintéticos,

como metotrexato, hidroxicloroquina, leflunomida e sulfassalazina. Esses medicamentos atuam

de forma não seletiva sobre a resposta imunológica e são amplamente disponíveis no mundo,

sendo especialmente relevantes em contextos de países de baixa e média renda, como o Brasil.

Dependendo da gravidade da doença e da resposta individual do paciente, troca-se o MMCD

sintético, podendo ser utilizados em monoterapia ou em combinação. A introdução precoce e

intensiva dessas terapias está associada à redução da progressão estrutural e à melhora dos

desfechos clínicos. Em casos refratários, torna-se necessário o uso de terapias mais específicas

.

Quando há a persistência da atividade da doença mesmo com uso de MMCD

sintéticos, são preconizados um conjunto de medicamentos elencados na segunda etapa do

tratamento, e que envolvem MMCD biológicos e MMCD sintéticos alvo-específicos, cuja

escolha deve considerar fatores como comorbidades, preferências do paciente e as diretrizes

terapêuticas estabelecidas pelo sistema de saúde . Dentre os MMCD

biológicos, há os medicamentos antifator de necrose tumoral - anti-TNF (certolizumabe pegol,

golimumabe, infliximabe, etanercepte e adalimumabe) e os não anti-TNF (abatacepte, e

tocilizumabe). Esses medicamentos possuem perfis de eficácia e segurança semelhantes, não

havendo, em geral, predileção por uma alternativa frente às demais. Para os casos de pacientes

já em tratamento com MMCD biológico e com resposta adequada, o uso do mesmo fármaco

deve ser mantido, não sendo preconizada sua troca por outro. Já os MMCD sintéticos alvo

específicos (baricitinibe, tofacitinibe e upacitinibe) também podem ser utilizados no lugar do

MMCD biológicos e possui como vantagens a possibilidade de ser usado por via oral e não

--- end of page=22 ---
## Página 24
necessitar de refrigeração para armazenamento. O uso do rituximabe é restrito no caso de

contraindicação absoluta a esses medicamentos .

A terceira etapa envolve os mesmos medicamentos da segunda etapa com a

diferença que é preconizado a troca por outro medicamento em caso de persistência da atividade

da doença em caso de uso do primeiro MMCD biológico ou sintético alvo-específico (Brasil,

2021).

Introduzidos no início dos anos 2000, MMCD biológicos representaram um avanço

expressivo no manejo da AR ao atuarem diretamente sobre alvos imunológicos específicos

.

A incorporação desses agentes à prática clínica teve impacto direto sobre o controle

da doença e a qualidade de vida dos pacientes. No Brasil, a disponibilização no SUS é

regulamentada pelos Protocolos Clínicos e Diretrizes Terapêuticas (PCDT). Esse modelo

estruturado de acesso proporcionou maior uniformidade no tratamento, mas também acentuou

desigualdades regionais, principalmente em áreas com escassez de especialistas (Moreira et al,

2024; Mega; Silva, 2023; Brasil, 2021).

Apesar do aumento significativo do arsenal terapêutico no tratamento AR, são

encontradas taxas relevantes de interrupção de tratamento e baixa adesão, associadas a fatores

como barreiras regionais de acesso, indisponibilidade de medicamentos e medo de efeitos

adversos, especialmente em relação a medicamentos injetáveis (Oliveira et al, 2023; Santos et

al, 2019). Tais aspectos reforçam a importância da educação em saúde e do acompanhamento

longitudinal. Desigualdades no acesso e variações nas práticas de prescrição agravam os

desafios na utilização eficaz desses medicamentos. Estudos apontam heterogeneidade

significativa na adoção e troca de MMCD biológicos entre os estados brasileiros. Diante desse

panorama, é imprescindível a articulação entre gestores federais, estaduais e locais para

--- end of page=23 ---
## Página 25
assegurar que o tratamento da AR seja efetivo, equitativo e sustentável em todo o território

nacional .

Uma alta adesão e persistência terapêuticas são fundamentais para o sucesso do

tratamento. Evidências apontam que a troca ( _switch_ ) entre MMCD biológicos é uma prática

comum, motivada por perda de eficácia ou efeitos colaterais. Especificamente, abatacepte e

tocilizumabe demonstraram melhores taxas de persistência em 12 meses em comparação a

fármacos como certolizumabe e infliximabe. Tais resultados indicam a necessidade de

individualizar o tratamento de acordo com o perfil clínico e as preferências do paciente (Santos

et al, 2019).

Em revisão sistemática da literatura sobre o _switch_ entre medicamentos

biossimilares na AR e colite ulcerativa identificou que o uso da persistência do tratamento é um

_proxy_ útil na análise da eficácia ou segurança do tratamento, uma vez que em todos os estudos

incluídos, a mudança ou interrupção do tratamento ocorreu de forma mais comum relacionada

à perda da eficácia ou presença de eventos adversos. Tal estudo também identificou que o

motivo mais comum da troca ou descontinuação do medicamento ocorreu pela perda da eficácia

e o menos comum, pela preferência do paciente .

Em relação à troca de medicamentos no tratamento da AR, o crescente arsenal

terapêutico resultou em um aumento nessas substituições. Anteriormente, os pacientes

transitavam entre tratamentos com diferentes modos de ação –também conhecido como

_swapping_ - e entre diferentes medicamentos do mesmo modo de ação (também conhecido

como _cycling_ ). Com a disponibilidade de biossimilares, um novo tipo de transição terapêutica

foi introduzido: a transição entre diferentes marcas do mesmo medicamento. Espera-se que esse

tipo de transição aumente ainda mais a taxa de troca, à medida que mais tratamentos

biossimilares se tornam disponíveis para um número maior de pacientes. A partir de tal

transição de uso para os biossimilares, projeta-se uma potencial economia de custos com sua

--- end of page=24 ---
## Página 26
introdução, visto que são geralmente mais baratos do que os medicamentos originadores

. Estudos realizados em outros países que analisaram

a proporção de pacientes que retornaram ao medicamento originador após a troca do biossimilar

variou de 1% a 26%, não sendo encontrados dados nacionais (Madenidou et al, 2019; De Cock

et al, 2018).

A introdução dos biossimilares, medicamentos que replicam a eficácia e segurança

dos MMCD biológicos de referência a um custo inferior, representa um marco na

sustentabilidade do SUS. A entrada no mercado de versões biossimilares do adalimumabe,

etanercepte e do infliximabe contribuíram na otimização dos recursos públicos (Mosegui et al,

2020). No entanto, o uso racional dessas alternativas exige atenção regulatória e vigilância pós

comercialização.

Os medicamentos biossimilares para AR iniciaram sua disponibilização no SUS a

partir de 2019, com o etanercepte . Tais medicamentos estão padronizados na

rede pública de saúde pelo CEAF.

**2.2** **Componente Especializado da Assistência Farmacêutica**

O CEAF é uma estratégia de acesso a medicamentos no âmbito do SUS,

caracterizado pela busca da garantia da integralidade do tratamento medicamentoso, em nível

ambulatorial, cujas linhas de cuidado estão definidas em Protocolos Clínicos e Diretrizes

Terapêuticos publicados pelo Ministério da Saúde (MS). Os medicamentos que fazem parte das

linhas de cuidado para as doenças contempladas neste Componente estão divididos em três

grupos conforme características, responsabilidades e formas de organização distintas:

- Grupo 1: medicamentos sob responsabilidade de financiamento pelo MS,

sendo dividido em:

--- end of page=25 ---
## Página 27
- Grupo 1A: medicamentos com aquisição centralizada pelo MS e

fornecidos às Secretarias de Saúde dos Estados e Distrito Federal, sendo

delas a responsabilidade pela programação, armazenamento, distribuição

e dispensação para tratamento das doenças contempladas no âmbito do

CEAF;

- Grupo 1B: medicamentos financiados pelo MS mediante transferência

de recursos financeiros para aquisição pelas Secretarias de Saúde dos

Estados e Distrito Federal sendo delas a responsabilidade pela

programação, armazenamento, distribuição e dispensação para

tratamento das doenças contempladas no âmbito do CEAF;

- Grupo 2: medicamentos sob responsabilidade das Secretarias de Saúde dos

Estados e do Distrito Federal pelo financiamento, aquisição, programação,

armazenamento, distribuição e dispensação para tratamento das doenças

contempladas no âmbito do CEAF; e

- Grupo 3: medicamentos sob responsabilidade das Secretarias de Saúde do

Distrito Federal e dos Municípios para aquisição, programação,

armazenamento, distribuição e dispensação e que está estabelecida em ato

normativo específico que regulamenta o Componente Básico da Assistência

Farmacêutica .

Os medicamentos do Grupo 1A são distribuídos trimestralmente aos Estados e

Distrito Federal, de acordo com a necessidade informada pelas respectivas Secretarias

Estaduais de Saúde. Assim, a SES deve manter os dados de consumo dos medicamentos

atualizados e encaminhados ao MS no momento da programação trimestral desses

medicamentos .

--- end of page=26 ---
## Página 28
A operacionalização do CEAF ocorre de forma descentralizada e está estruturada

dentro da rede do SUS, envolvendo instâncias estaduais e municipais. Assim, cabem às SES a

coordenação dos processos, enquanto a dispensação dos medicamentos pode ocorrer em

farmácias estaduais ou municipais. Essa descentralização permitiu maior capilarização do

acesso, mas também trouxe desafios como infraestrutura deficiente, dificuldades de gestão local

e desigualdades regionais não adequadas de medicamentos .

A operacionalização do CEAF também envolve fluxos normativos, como a

exigência de conformidade com PCDT definidos pelo MS, sendo essa uma condição essencial

para a dispensação de medicamentos no âmbito do CEAF; embora barreiras como ausência de

profissionais capacitados e falhas na triagem de documentos comprometam essa adesão em

diversas unidades .

A organização dos serviços do CEAF, ancorada em PCDT e em etapas formais de

autorização/renovação, ainda apresenta gargalos estruturais (infraestrutura insuficiente,

qualificação do pessoal, filas em serviços centralizados etc.) e falhas de coordenação com a

rede de atenção à saúde especializada, o que afeta o acesso e a continuidade do tratamento.

Estudos qualitativos descrevem fluxos “aquém do esperado”, comunicação frágil entre atores,

baixa capacidade de monitorar resultados clínicos e baixa implementação de serviços clínicos

farmacêuticos. Quantitativamente, tempos prolongados entre a consulta e a primeira

dispensação foram documentados e associam-se a menor persistência, indicando que atrasos

processuais comprometem a manutenção do uso (Junior et al., 2022; Fatel et al, 2021; Rover et

al, 2016; Lima-Dellamora et al, 2012).

A densidade populacional e a de médicos especialistas entre os estados também têm

sido descritas como variáveis que interferem no acesso aos medicamentos do CEAF, devido à

variação na disponibilidade de consultas médicas e de exames exigidos pelos PCDT em tempo

oportuno. Embora os estudos não quantifiquem diretamente as densidades de especialistas, uma

--- end of page=27 ---
## Página 29
inferência plausível, à luz das evidências, é que estados/regiões com maior concentração de

população e de serviços especializados tendem a ofertar consultas e exames com mais

regularidade, reduzindo etapas de autorização e favorecendo a persistência. Por outro lado, a

concentração de prescrições em centros de especialidades esteve associada a tempos de espera

maiores até a dispensação, o que reforça o papel da distribuição de especialistas como

determinante do acesso e da continuidade (Junior et al, 2022; Rover et al, 2021; Silva et al,

2019). Nessa direção, a descentralização para farmácias municipais é vista como um

mecanismo para mitigar os efeitos da concentração geográfica de especialistas sobre o acesso

e a persistência no uso .

A solicitação de medicamentos ocorre pelo indivíduo, ou seu responsável, o qual

encaminha uma cópia de documentos pessoais e laudos médicos que comprovem o diagnóstico

e que não haja nenhuma contraindicação de uso do medicamento solicitado. Esses documentos

são avaliados, tecnicamente, por profissionais da área da saúde quanto ao preenchimento dos

critérios preconizados nos PCDT. Após o deferimento, há a autorização dessa solicitação,

iniciando-se o processamento da Autorização de Procedimentos Ambulatoriais (APAC), e o

indivíduo começa a receber seu medicamento. Todas as dispensações no CEAF devem ser

informadas ao MS pelo Sistema de Informações Ambulatoriais (SIA/SUS) cujo instrumento de

registro para tal envio ocorre por meio da APAC. A APAC integra o SIA/SUS e é de caráter

relevante na operacionalização dos procedimentos ambulatoriais que prescinde de autorização.

Ao originar a APAC, são inseridas informações como código do estabelecimento de saúde

solicitante, informações do paciente (número do cartão nacional de saúde, nome da mãe,

endereço completo, município, data de nascimento, gênero) e dados do procedimento

autorizado (quantidade de medicamento e doença que originou a solicitação, por meio da CID

10) .

--- end of page=28 ---
## Página 30
Cada procedimento é composto por uma série de atributos que designam as condições

que devem ser preenchidas para que a APAC possa ser autorizada, como, por exemplo, a

quantidade máxima de medicamento a ser fornecida e para qual código da CID-10. Os atributos

são características inerentes a cada procedimento constante dessa tabela e estão relacionados

com as qualificações dadas ao próprio procedimento, estabelecimento de saúde, usuário e a

política de financiamento . Em termos práticos, uma APAC autorizada significa

que a União autorizou o faturamento daquele procedimento e que o Estado poderá executá-lo.

Por outro lado, os custos de uma APAC não autorizada, se executada, recairão sobre os cofres

da SES competente. Uma APAC compreende a dispensação de um medicamento para uma

indicação, por um período de até três meses a um usuário. Assim, a competência de uma APAC

é de até 3 meses, ou até 3 dispensações, sendo mandatório que o Estado envie ao MS, a cada

mês de competência, a quantidade de unidades farmacológicas dispensadas ao usuário, podendo

ajustar esta quantidade para zero quando não houver a efetiva dispensação .

Apesar de todos os mecanismos de regulação do CEAF e seu alto impacto no SUS,

não há dados precisos que informem o número de indivíduos tratados. A forma de

processamento dos dados enviados pelas Secretarias Estaduais de Saúde ao MS não está

estruturada de maneira a produzir informações centradas no indivíduo, mas sim em vários

procedimentos isolados .

Todos os MMCD biológicos e sintéticos alvo-específico disponibilizados para AR

pertencem ao grupo 1A do CEAF. Em 2023, o Ministério da Saúde adquiriu 63

medicamentos biológicos distintos pelo CEAF, com um gasto de R$ 6,872 bilhões, o que

demonstra o impacto e a importância de uma análise aprofundada sobre essa classe de

medicamentos .

--- end of page=29 ---
## Página 31
**2.3** **Medicamentos Biológicos e biossimilares**

**2.3.1** **Conceito**

Os medicamentos biológicos provêm de organismos vivos modificados através de

técnicas de biotecnologia, induzindo essas células a expressarem a substância ativa do

medicamento. Estas substâncias ativas, geralmente proteínas, são macromoléculas com

estrutura tridimensional complexa, significativamente diferentes das moléculas de fármacos

sintéticos tradicionais . Segundo a ANVISA, medicamentos

biológicos são _medicamentos obtidos a partir de fluidos biológicos ou de tecidos de origem_

_animal ou medicamentos obtidos por procedimentos biotecnológicos_ ”. Nesse sentido,

esclarece-se que a definição agrega tanto os medicamentos comumente chamados de

inovadores, originadores ou de referência, quanto os medicamentos biossimilares (Brasil,

2010).

Com a evolução do mercado farmacêutico, a expiração das patentes dos biológicos

originou um novo segmento terapêutico: os medicamentos biossimilares. Analogamente à

indústria farmacêutica de genéricos baseada na síntese química, a expiração das patentes de

medicamentos biológicos possibilitou o surgimento desse segmento. Estes são medicamentos

desenvolvidos a partir de proteínas terapêuticas cujas patentes expiraram ou estão em vias de

expiração e buscam alta similaridade com um produto de referência (Guerra; Silva; Carnut,

2023).

Por medicamento biossimilar, entende-se um biofármaco similar a um

medicamento biológico que, para ser aprovado, tem de demonstrar qualidade, segurança e

eficácia comparáveis às do biofármaco original, utilizado como medicamento de referência

. Há uma convergência internacional das principais agências regulatórias sobre

--- end of page=30 ---
## Página 32
as evidências necessárias para caracterizar um biossimilar: caracterização analítica e funcional

de alta resolução, estudos não clínicos quando necessários, estudos de farmacocinética e

farmacodinâmica e, se indicado, ensaios clínicos confirmatórios em populações e desfechos

sensíveis, com avaliação robusta de imunogenicidade. A extrapolação de indicações é admitida

quando há justificativa científica coerente (mecanismo de ação, farmacodinâmica,

imunogenicidade etc) e consta em diretrizes das agências regulatórias de medicamentos dos

Estados Unidos, Canadá, União Europeia e Brasil (Rahalkar, Sheppard, Salek, 2021; Feagan

et al, 2020).

Contudo, é fundamental distinguir biossimilares de medicamentos genéricos. O

conceito de medicamento genérico, baseado na bioequivalência com o produto de referência,

não se aplica diretamente aos biossimilares, cuja substância ativa não é idêntica à do produto

original, mas semelhante. Dessa forma, genéricos e biossimilares seguem marcos regulatórios

distintos, demandando diferentes níveis de evidência de eficácia clínica, segurança e qualidade

.

A complexidade técnica dos biossimilares impõe desafios tecnológicos e

regulatórios. O desenvolvimento desses medicamentos exige domínio avançado da tecnologia,

robustez de processos produtivos e estratégias de desenvolvimento comparáveis às adotadas

pelas empresas originadoras. Essa complexidade justifica o alto investimento requerido para o

desenvolvimento e validação clínica dos biossimilares, especialmente relevantes diante das

doenças crônicas e degenerativas, cujo impacto econômico e epidemiológico aumenta com o

envelhecimento populacional .

--- end of page=31 ---
## Página 33
**2.3.2** **Intercambialidade**

Nesse contexto, a intercambialidade entre biossimilares e produtos originadores

constitui uma questão regulatória controversa. A OMS publicou diretrizes em 2009 para

avaliação de biossimilares, delegando aos órgãos reguladores nacionais a decisão sobre

intercambialidade. No Brasil, a Anvisa utiliza a abordagem de comparabilidade como principal

via regulatória, exigindo dados clínicos e laboratoriais consistentes que atestem ausência de

diferenças clinicamente significativas em relação ao biológico de referência .

A regulamentação brasileira foi formalizada com a RDC no 55/2010, marco para o

registro de biossimilares. Esta norma prevê duas vias regulatórias: comparabilidade e

desenvolvimento individual. Os estudos de comparabilidade devem demonstrar que não

existem diferenças clinicamente significativas com o biológico comparador. Ressalta-se,

entretanto, que essa constatação de similaridade deve envolver a totalidade da evidência

disponível: provas de qualidade, segurança e eficácia por meio de dados pré-clínicos

(caracterização, atividade, pureza) e clínicos (comparação com o produto inovador) (Brasil,

2018). A via de comparabilidade é mais rigorosa, permitindo extrapolação para outras

indicações, enquanto a via individual apresenta exigências reduzidas, sendo limitada para

medicamentos como anticorpos monoclonais. A via de “desenvolvimento individual” dispensa

exercício de comparabilidade com dossiê reduzido, o que gera preocupação com relação à sua

utilização, principalmente na regulamentação dos biossimilares de anticorpos monoclonais.

Porém, a extrapolação das indicações, um importante e polêmico ponto sobre biossimilares,

não é permitida por esta via. Ainda assim, a nomenclatura adotada pela RDC 55/2010 apresenta

desafios interpretativos. O termo “produto biológico” refere-se ao biossimilar, enquanto

“biológico novo” se refere ao medicamento originador, gerando ambiguidades e demandando

ajustes terminológicos alinhados à literatura científica internacional .

--- end of page=32 ---
## Página 34
Em relação à intercambialidade dos medicamentos biossimilares, a ANVISA

orienta que tal decisão cabe ao médico prescritor. Comparativamente, há divergências

relevantes entre Brasil e outros mercados. Nos Estados Unidos, existe a designação regulatória

de “ _interchangeable_ ”, que pode habilitar substituição na farmácia sob leis estaduais; pois a

nomenclatura adota sufixos de quatro letras ao nome não proprietário para apoiar a

rastreabilidade. Na União Europeia, não há designação central de intercambialidade e as regras

de substituição variam por Estado‐Membro; no Canadá, a substituição é definida em nível

provincial; na Austrália, a PBAC pode identificar produtos para permitir substituição com

supervisão do prescritor. Já no Brasil, não há substituição automática e a identificação usa o

mesmo nome do princípio ativo do originador, o que aumenta a necessidade de registrar marca

e lote nos sistemas assistenciais e nas notificações — uma lacuna operacional ainda observada

em parte da América Latina (Alnaqbi et al, 2023; Rahalkar, Sheppard, Salek, 2021; Scheinberg

et al, 2018; Morkens et al, 2017).

Quanto à efetividade e segurança sobre o switch entre originador e biossimilares,

estudos apontam que trocas únicas entre o originador e o biossimilar, quando aprovadas

segundo padrões regulatórios, não geram diferenças clinicamente relevantes; contudo, dados

sobre múltiplas trocas e trocas entre biossimilares são mais limitados. A literatura recomenda

programas de comunicação estruturada para mitigar nocebo e apoiar transições planejadas,

especialmente em contextos de compras públicas .

Tanto na Europa como no Brasil os pacientes, farmacêuticos e médicos têm

poucos incentivos para mudar de um biológico de referência para um biossimilar e, na verdade,

- único ator interessado é o sistema de saúde pagador. Em um mercado competitivo, os

fabricantes de biossimilares podem reduzir seus custos de desenvolvimento e aprovação,

mas terão custos de marketing maiores do que as empresas do produto referência, para

provar que seus produtos são comparáveis ou mesmo melhores . Revisão

--- end of page=33 ---
## Página 35
integrativa sobre aspectos farmaeconômicos aponta que biossimilares dificilmente atingem os

mesmos níveis de desconto que genéricos tradicionais. Isso decorre dos elevados custos

associados ao desenvolvimento, fabricação biotecnológica, comunicação com profissionais de

saúde e necessidade de estudos pós-comercialização, o que limita sua adoção imediata (Guerra

Silva; Carnut, 2023).

Apesar disso, os biossimilares representam uma oportunidade estratégica em

mercados emergentes. O menor rigor regulatório, proteção de patentes reduzida e incentivos

públicos tornam esses países ambientes favoráveis . No Brasil, a

produção nacional de biossimilares por meio de transferência de tecnologia para laboratórios

públicos avança como estratégia de soberania sanitária. Baseado na demanda dos principais

medicamentos biológicos pelo SUS, o governo estabeleceu a prioridade sobre sete

medicamentos biológicos, a serem produzidos como biossimilares, mediante parcerias

público privadas conhecidas como Parcerias para o Desenvolvimento Produtivo (PDP),

envolvendo a participação de laboratórios públicos e privados e transferidores de

tecnologia. Apesar de todas as dificuldades inerentes à sua implementação, o programa é

uma oportunidade única de estabelecer, num primeiro momento, o desenvolvimento da

indústria farmacêutica de biotecnologia da saúde no país, e posteriormente com o domínio da

expertise, inovar criando biológicos inovadores .

**2.3.3** **Disponibilidade de biossimilares para AR no SUS**

O infliximabe foi o primeiro anticorpo monoclonal incluído em uma PDP.

Produzido pela parceria entre Janssen-Cilag, Bionovis e Bio-Manguinhos, representou mais de

80% das aquisições do MS em 2015, totalizando cerca de 180 mil unidades, ao custo

--- end of page=34 ---
## Página 36
aproximado de R$175 milhões . Entretanto, a transferência de tecnologia

não ocorreu especificamente envolvendo um biossimilar, não havendo questões acerca da

intercambialidade no SUS.

O primeiro medicamento biossimilar indicado para AR e disponibilizado no SUS

por meio do MS foi o etanercepte, em 2019. Partiu-se da premissa que os medicamentos

biossimilares têm maior competitividade frente aos produtos de referência, e considerando a

contínua necessidade de aperfeiçoamento da aplicação de recurso, a busca pela efetividade das

ações e serviços de saúde, com vistas ao aprimoramento das políticas de saúde e a garantia da

sustentabilidade do SUS. Ao mesmo tempo, firmou-se uma PDP entre o Biomanguinhos, sendo

- parceiro privado a empresa Bionovis AS. e Samsung Bioepis Co. Ltda, responsável pela

produção nacional do insumo farmacêutico ativo. Isso posto, esse biossimilar foi

preferencialmente adotado no SUS .

Em 2022, o MS iniciou o fornecimento de outros dois biossimilares indicados para

AR: infliximabe e adalimumabe. Da mesma forma que o etanercepte, a distribuição desses

medicamentos também ocorreu de forma simultânea ao medicamento originador, tendo em

vista a capacidade de fornecimento dos laboratórios públicos. No caso do adalimumabe, 40%

da demanda era fornecida pelo biossimilar produzido por meio de uma PDP entre a Fiocruz,

Bionovis e Fresenius, 30% era fornecido outro biossimilar produzido por meio de PDP entre

Butantan e a Sandoz enquanto o restante era fornecido o biológico originador por meio de

pregão. Da mesma forma, o infliximabe biossimilar disponibilizado ocorreu via pregão, de

forma a complementar a necessidade de abastecimento da rede, vistoa capacidade máxima

disponibilizada via PDP .

Cabe ressaltar que o desafio da adoção de biossimilares vai além da produção. Sua

inclusão em protocolos clínicos, listas oficiais de medicamentos e a logística integrada de

aquisição, armazenamento, distribuição, prescrição e monitoramento pós-comercialização

--- end of page=35 ---
## Página 37
exigem gestão estratégica e planejamento integrado para garantir segurança e efetividade

terapêutica em larga escala .

Além do mais a intercambialidade do biológico originador para o biossimilar

continua a suscitar debate técnico. Enquanto a intercambiabilidade entre medicamentos

genéricos é irrestrita, o mesmo não ocorre com os biossimilares, dada a extensa e complexa

estrutura molecular, já que terão variabilidade estrutural não somente entre fabricantes e mesmo

entre lotes de um mesmo fabricante –inclusive no originador. Outro aspecto importante se

refere à troca entre os biológicos originais e os biossimilares acerca da possibilidade de

provocar reação imune, acarretando a formação de anticorpos contra o medicamento,

fenômeno denominado imunogenicidade .

A imunogenicidade pode ser influenciada por diversos fatores: variação da

sequência de proteínas, glicosilação, célula hospedeira, contaminação e impurezas relacionadas

ao processo de produção, formulação e armazenamento, via de administração, dose e duração

do tratamento, características dos pacientes, tipos de anticorpos e fatores desconhecidos. Nesses

casos, a imunogenicidade produz anticorpos antidroga que podem causar a neutralização dos

fármacos, afetando as propriedades farmacodinâmicas e farmacocinéticas, com possibilidade

de tornar o tratamento ineficaz .

Nesse sentido, para diminuir a possibilidade de imunogenicidade, o fornecimento

do etanercepte biossimilar pelo MS foi priorizado para atendimento de pacientes que iniciaram

- tratamento com este fármaco e para os casos que o paciente utilizou pelo menos por um ano

- tratamento com o biológico originador para que, somente assim, houvesse a troca para o

biossimilar . Posteriormente, em 2020, o MS definiu um percentual de 60% de

entrega entre o medicamento biossimilar fornecido pela Fiocruz sendo o restante fornecido o

medicamento originador.

--- end of page=36 ---
## Página 38
Entretanto, mesmo com tais ações, ainda há resistência quanto a troca de

medicamentos biológicos originadores por biossimilares no tratamento da AR, sendo

documentada na literatura internacional e, de forma mais limitada, no contexto brasileiro. Esta

resistência se manifesta tanto do lado dos médicos prescritores (principalmente

reumatologistas) quanto dos pacientes, e está ligada a fatores psicológicos, clínicos e

estruturais.

Em relação aos médicos, estudo realizado na Alemanha indicou preferência dos

reumatologistas pelo originador do infliximabe em mais de 90% dos casos .

Em estudo multicêntrico internacional que incluiu o Brasil, reumatologistas que atuam no Brasil

demonstraram maior relutância em prescrever biossimilares em comparação a outros países.

Médicos menos experientes, especialmente no Brasil, demonstraram mais hesitação em

prescrever biossimilares devido à falta de familiaridade. A justificativa mais frequente dada por

reumatologistas brasileiros foi a ausência de dados locais de mundo real e uma percepção de

que as diretrizes existentes não davam segurança suficiente para realizar a troca entre

originadores e biossimilares. Também foram apontados como fatores para não indicar o

biossimilar foi a falta de familiaridade com os dados de segurança e eficácia, preocupações

com imunogenicidade, receio de aumento da atividade da doença em pacientes já estabilizados

com biológicos originadores e ausência de protocolos de intercambialidade validados

clinicamente .

Em relação à percepção dos pacientes, muitos desconhecem o conceito de

biossimilar enquanto outros são relutantes em trocar o medicamento originador pelo

biossimilar, especialmente quando a substituição foi motivada por razões não clínicas, como

questões econômicas sob a ótica do pagador. Essa percepção evidencia a importância do

trabalho de educação em saúde e de implementação disseminado do letramento em saúde. Tais

estratégias, além de propiciarem o desenvolvimento da autonomia e a corresponsabilidade do

--- end of page=37 ---
## Página 39
cuidado, podem ser aplicadas rapidamente, são de fácil compreensão e não requerem altos

custos ou tecnologias avançadas (Cobilinschi et al, 2019; Martins et al, 2017; Narayanan et al,

2014). Além da resistência da substituição estar fortemente relacionada à confiança que o seu

médico transmite nas informações, foram reportadas preocupações quanto ao receio dos efeitos

adversos e de retorno da atividade da doença, além de dúvidas quanto à eficácia do biossimilar

(Kovitwanichkanont et al, 2020; Cobilinschi et al, 2019; Neto et al, 2016; Narayanan et al,

2014). Tais questões exacerbam o efeito nocebo, que distorce a percepção de eficácia do

medicamento. Revisão sistemática que analisou taxas de efeitos adversos e abandono de

tratamento mostrou que estudos abertos ( _open-label_ ) possuíam taxas de descontinuação

maiores que estudos duplo-cegos, o que sugere a influência de expectativas negativas (Odinet,

2018). Assim, a substituição dos medicamentos biológicos originadores pelos biossimilares em

doenças inflamatórias é particularmente vulnerável ao efeito nocebo, exatamente pelas

expectativas negativas criadas em ambientes onde faltam explicações adequadas sobre a troca

. O conjunto de tais fatores tem proporcionado preocupações sobre a adesão

ao tratamento com biossimilares.

**2.4** **Adesão a medicamentos**

Há um número relevante de evidências sobre a eficácia dos MMCD para a AR;

entretanto, as taxas de adesão medicamentosa permanecem abaixo do ideal, variando entre 30%

e 80%, fato que aumenta o risco de danos a longo prazo causados pela doença não controlada

. A não adesão medicamentosa é uma questão multifacetada,

influenciada por fatores relacionados ao paciente e características da doença e dos

medicamentos envolvidos. Embora sejam necessárias intervenções mais eficazes para aumentar

--- end of page=38 ---
## Página 40
a adesão medicamentosa, este fenômeno permanece pouco estudado com MMCD (Joplin et al;

2015).

O texto mais comumente citado para a definição de adesão do paciente é um artigo

de Sackett e Haynes (1976) que definiu adesão como a medida em que o comportamento do

paciente (em termos de tomar medicamentos, seguir dietas ou executar outras mudanças no

estilo de vida) coincide com a prescrição clínica . Entretanto, revisão

estruturada da literatura ainda demonstra uma variedade recente de inconsistências conceituais

sobre o termo “adesão” ao medicamento ou pelo paciente em estudos que avaliaram a adesão à

terapia a partir de registros eletrônicos de prescrição ou dispensação (Forbes et al, 2018; Raebel

et al, 2013).

Em 2003, a adesão ao medicamento, e não mais a adesão do paciente conforme

mencionado por Sackett e Haynes (1976), foi incluída no escopo do conceito geral de adesão

adotado pela OMS, que a definiu como “a extensão na qual o comportamento de uma pessoa

corresponde a recomendações acordadas com um profissional de saúde”. No que se refere ao

tratamento medicamentoso, pode-se considerar a adesão como a medida em que um paciente

age de acordo com o intervalo e a dose prescritos de um regime de dosagem; sendo um fator

essencial à eficácia de todas as terapias farmacológicas, e particularmente crítica em casos de

doenças crônicas. A não adesão à farmacoterapia conduz a resultados clínicos com desfecho

negativo e eleva os custos do cuidado, comprometendo a efetividade do tratamento (Osterberg;

Blaschke, 2005; WHO, 2003).

Segundo a OMS, a prevalência da não adesão a medicamentos é tão alarmante que

a implementação de melhorias na adesão aos tratamentos existentes pode resultar tanto em

benefícios para a saúde, quanto no desenvolvimento de novos tratamentos. O marco teórico da

OMS é amplo, por considerar muitos determinantes da adesão. Desde aqueles mais distantes ao

paciente (que incluem o sistema de saúde e os serviços) aos mais próximos, como questões

--- end of page=39 ---
## Página 41
ligadas ao medicamento . Para que se justifique medir adesão, alguns critérios

precisam ser respeitados, como uma prescrição orientada por necessidade terapêutica

comprovada, indicação correta de dose, posologia, tempo de tratamento, bem como a

disponibilidade de quantidade adequada de medicamentos .

A adesão medicamentosa pode ser dividida em três componentes principais: início,

implementação e descontinuação. O início ocorre quando o paciente administra a primeira dose

de um medicamento prescrito; a implementação é a extensão em que a administração real de

um paciente corresponde ao regime de dosagem prescrito, desde o início até a última dose e; a

descontinuação ocorre quando o paciente para de tomar o medicamento prescrito, por qualquer

motivo .

A persistência é o período de tempo entre o início e a última dose, que precede

imediatamente a descontinuação. A persistência é uma variável de tempo com uma origem

temporal bem definida (início) e um ponto final, que é o momento da descontinuação do

tratamento. O ponto final pode ser censurado caso não seja observado durante o período

estudado. Nesse aspecto, curvas de Kaplan-Meier, persistência mediana ou proporção de

pacientes persistentes em um ponto de tempo bem definido são as representações mais

frequentemente utilizadas .

Não há um padrão-ouro de aferição da adesão ao medicamento que seja consenso

na literatura científica. É possível encontrar um conjunto variável de métodos e de instrumentos,

os quais apresentam vantagens e desvantagens distintas, e podem ser categorizados como

diretos ou indiretos. Dentre os métodos diretos, tem-se a avaliação plasmática do medicamento,

porém trata-se de um procedimento caro, invasivo e que sofre influências dos graus de absorção

e distribuição do medicamento em cada indivíduo. Em relação aos métodos indiretos, há uma

variedade de formas de análise, os quais incluem questionários ao paciente, contagem de

comprimidos e taxa de posse do medicamento. Os métodos indiretos são mais simples e menos

--- end of page=40 ---
## Página 42
onerosos de serem executados e a escolha do método a ser empregado dependerá das

características do local e dos pacientes .

Nesse aspecto, a análise da persistência ao tratamento medicamentoso se apresenta

como uma medida sensível para análise indireta da adesão ao medicamento. Embora possua

limitações que são afetadas pelo desperdício, estocagem e efetiva utilização conforme prescrito,

tem apresentado resultados sensíveis para análise da adesão para doenças crônicas (Forbes et

al, 2018). Nesses aspectos, estudos que utilizam dados de registro de dispensação para avaliação

da persistência são precisos, fáceis e baratos (Forbes et al, 2018; Raebel et al, 2013; Gwadry

Sridhar et al, 2009).

Dentre os métodos para análise da persistência, os instrumentos mais comumente

utilizados para análise de medida de posse são o _Medication Possession Ratio_ (MPR) e o

_Proportion of Days Covered_ (PDC). Ambos os instrumentos medem o intervalo temporal único

ou múltiplo (somatório) no qual o paciente teve disponibilidade do medicamento, sendo

apresentado como medidas contínuas, mas geralmente também são categorizadas (por exemplo,

baixa ou inadequada vs. moderada vs. alta ou adequada adesão). Essas medidas exigem dados

como a data da dispensação do medicamento, dias de suprimento dispensados com cada

dispensação para estimar a disponibilidade e o consumo de medicamentos, geralmente

estimados entre a primeira e as dispensações terminais dentro de uma janela de observação

.

Embora não se possa presumir, necessariamente, que a persistência do

medicamento indique adesão, parece correto afirmar que a ausência do medicamento constitui

um fator para a não adesão. Logo, a relevância desses indicadores é clara na identificação de

pacientes que necessitem de orientação ou apoio para melhorar o uso de medicamentos em

doenças crônicas .

--- end of page=41 ---
## Página 43
Em relação ao MPR, trata-se de um instrumento que permite estimar a proporção

(ou percentual) de dias com fornecimento do medicamento durante um período especificado ou

ao longo de intervalos de reabastecimento. Seu cálculo ocorre a partir da razão entre o total de

dias fornecidos e o número de dias no período de observação. Dentre seus pontos fortes

destacam-se a facilidade do cálculo, a possibilidade de ser uma medida categórica ou contínua

e com resultados semelhantes ao PDC, de forma geral, ao analisar um medicamento. No entanto

suas fraquezas são referentes a possuir vários formatos de cálculo, subestimar a adesão quando

houver reabastecimentos e haver registro de, ao menos, três dispensações para maior precisão.

Tal instrumento tem sido o mais utilizado para análise da adesão a medicamentos para doenças

crônicas .

No tratamento medicamentoso da AR, revisão sistemática da literatura com

metanálise encontrou uma adesão ao medicamento de 66% (IC95% 58% - 75%), entretanto,

com a presença de alta heterogeneidade estatística (I = 95,31%), fato que inviabiliza a

utilização prática desse resultado. Entretanto, alguns achados permanecem importantes. Os

estudos selecionados tiveram um acompanhamento médio de 10,4 meses (com intervalo entre

1 e 36 meses) na qual a taxa de adesão diminui ao longo do tempo. Dentre os instrumentos

encontrados para análise da adesão (MPR, PDC, questionário autorrelatado, entrevista,

contagem de comprimido e dosagem sanguínea do medicamento) não foi encontrada diferença

estatisticamente significativa entre os métodos usados para medir a porcentagem de adesão (p

= 0,2) .

A adesão ao tratamento medicamento da AR ainda continua abaixo do ideal. Em

nove estudos internacionais realizados entre 1988 e 2010, demonstrou variação da adesão entre

22% (subutilização) e 107% (uso excessivo), a depender da população estudada, tempo de

seguimento e método de mensuração empregado .

--- end of page=42 ---
## Página 44
Um aspecto importante a ser considerado é que a adesão medicamentosa na AR

também é uma característica dinâmica, que não permanece estável ao longo do tempo. Isso é

confirmado por dois estudos longitudinais que avaliaram a adesão medicamentosa em pacientes

com AR, que sugerem que 12% a 24% dos pacientes com AR são consistentemente não

aderentes, enquanto apenas 30% a 35% são consistentemente aderentes. Além disso, ao

contrário dos estudos transversais, é relevante notar que os estudos longitudinais que incluem

pacientes desde o início do tratamento também irão mensurar a não adesão inicial. Portanto, o

reconhecimento da natureza dinâmica da adesão medicamentosa (tanto na adesão inicial quanto

na execução do regime terapêutico) é essencial ao considerar estratégias para aprimorar

comportamentos inadequados em relação ao uso dos medicamentos (Bemt; Zwikker; Ende,

2012).

Nesse aspecto, os estudos sobre adesão a medicamentos para AR no país

apresentam desafios específicos relacionados aos contextos regionais, desigualdade social e

estrutura de saúde. A Pesquisa Nacional sobre Acesso, Utilização e Promoção do Uso Racional

de Medicamentos, realizada entre 2013 e 2014, identificou que aproximadamente 30,8% dos

adultos com doenças crônicas apresentaram baixa adesão ao tratamento em nível nacional, a

partir de questionário autorrelatado, com prevalências ainda mais elevadas entre os mais jovens

(20–39 anos) e moradores das regiões Nordeste e Centro-Oeste .

Em relação à AR, análise de pacientes tratados no SUS com MMCD biológicos

anti-TNF entre 2006 e 2014, encontrou uma persistência de tratamento de 51,8% em 12 meses.

Os biológicos com maior taxa de persistência foram abatacepte e golimumabe. Já os pacientes

em uso de infliximabe e certolizumabe, mais jovens ou residentes em regiões com maiores

desigualdades socioeconômicas, apresentaram persistência significativamente menor (Santos

et al, 2019). Estudo realizado em Minas Gerais em 2011 encontrou que 33,5% dos pacientes

em uso de adalimumabe ou etanercepte para doenças reumáticas pelo SUS foram considerados

--- end of page=43 ---
## Página 45
não aderentes. Fatores como idade entre 19 e 39 anos, sexo feminino, AR como diagnóstico

principal e uso inicial de etanercepte foram associados à menor adesão em comparação ao uso

do adalimuambe . Tais achados foram convergentes com a

literatura, nas quais foram demonstradas baixa adesão ao tratamento com MMCD biológicos

anti-TNF para AR no SUS, embora com taxas de adesão maiores, com variações de até 60%

.

**2.5** **Aspectos conceituais e desafios da pesquisa farmacoepidemiológica**

A farmacoepidemiologia é uma disciplina relativamente recente, com menos de 50

anos de desenvolvimento, sendo que o termo foi utilizado pela primeira vez há pouco mais de

duas décadas. Anteriormente, expressões como "epidemiologia farmacêutica", já buscavam

descrever a mesma proposta conceitual. De forma simplificada, a farmacoepidemiologia pode

ser definida como a aplicação de métodos epidemiológicos para o estudo dos efeitos de

medicamentos, incluindo vacinas, tratamentos biológicos e terapias baseadas em células. Ao

empregar estudos com grandes números de indivíduos, essa abordagem se afasta, em parte, das

preocupações mais restritas dos estudos clínicos de fase III, pois os efeitos clínicos de

medicamentos são frequentemente melhor estimados em grandes populações (Zureik; Cuenot;

Bégaud, 2023; Montastruc et al, 2019; Moore, Blin; Droz, 2019).

Por definição, os estudos de farmacoepidemiologia não são intervencionistas. A

farmacoepidemiologia, portanto, está centrada no uso de medicamentos em condições reais de

vida, particularmente na fase clínica IV de uso do medicamento. Essa área do conhecimento

busca investigar o uso, a efetividade e a segurança dos medicamentos fora do ambiente

controlado dos ensaios clínicos, partindo da prática clínica cotidiana para descrever, analisar e

interpretar o comportamento terapêutico em larga escala. Desta forma, esta área de pesquisa é

--- end of page=44 ---
## Página 46
particularmente relevante pois auxilia na identificação de potenciais áreas de melhoria na gestão

da saúde, além de otimizar práticas de prescrição e uso dos medicamentos (Zureik; Cuenot;

Bégaud, 2023; Montastruc et al, 2019; Moore, Blin; Droz, 2019).

Nesse aspecto, a farmacoepidemiologia é uma área essencial para o monitoramento

do uso de medicamentos, avaliação de sua efetividade e segurança em contextos populacionais

reais, além de subsidiar a formulação de políticas públicas em saúde. No Brasil, as bases de

dados do SUS representam uma fonte valiosa de informações para esses estudos, considerando

seu amplo alcance territorial, cobertura universal e caráter longitudinal. Sistemas como o SIH

SUS (Sistema de Informações Hospitalares), SIA-SUS (Informações Ambulatoriais) oferecem

dados administrativos e clínicos sobre atendimentos, internações, dispensação de

medicamentos e desfechos, permitindo análises em grande escala sobre padrões de uso, adesão

e eventos adversos de medicamentos .

Essas bases proporcionam cobertura nacional e longitudinal, viabilizando estudos

populacionais com ampla representatividade geográfica e socioeconômica. Segundo Leal et al.

(2022), o repositório de dados do SUS permite pesquisas epidemiológicas e

farmacoeconômicas, tornando-se um dos principais instrumentos de suporte à avaliação de

políticas públicas de saúde relacionadas a medicamentos.

Apesar do seu potencial, a utilização das bases do SUS em pesquisas

farmacoepidemiológicas enfrenta importantes barreiras estruturais e técnicas. A fragmentação

dos sistemas – por exemplo, SIH, SIA, SIM e CNES – dificulta o rastreamento de pacientes ao

longo do tempo e a vinculação entre registros devido à ausência de identificadores únicos entre

os bancos de dados, o que compromete investigações longitudinais essenciais na

farmacoepidemiologia . Além disso, problemas como campos

incompletos, codificação inconsistente de medicamentos e eventos adversos, e subnotificação

--- end of page=45 ---
## Página 47
das informações clínicas afetam diretamente a acurácia dos estudos (Leal et al, 2022; Coeli et

al, 2021; Martins et al, 2018).

Nos últimos anos, diversas iniciativas vêm sendo desenvolvidas com o objetivo de

superar esses obstáculos e ampliar as possibilidades analíticas das bases do SUS. Estudos

demonstram o sucesso de técnicas de linkage para integração de milhões de registros e construir

bases de dados centradas no indivíduo, viabilizando análises robustas em

farmacoepidemiologia . Além disso, esforços de

catalogação e caracterização das bases disponíveis, como realizado por Leal et al. (2022),

auxiliaram pesquisadores na identificação das fontes mais adequadas para cada tipo de

investigação, promovendo o avanço da pesquisa em farmacoepidemiologia baseada em dados

reais no contexto do SUS.

A utilização de biossimilares no contexto brasileiro ainda carece de investigação

farmacoepidemiológica aprofundada, visto que não foram identificados estudos com

abordagem específica ou sistemática sobre o tema no país. A maioria dos estudos concentra-se

em países europeus, Estados Unidos, Canadá e, em alguns casos, incluem mercados

emergentes, mas sem incluir dados ou discussões específicas sobre o Brasil ou a América Latina

(Kim; Arias; Gavura, 2024; Kumar et al, 2024; Leache; Gutiérrez; Tirapu, 2022; Barbier et al,

2020; Trifirò et al, 2018).

Em relação aos estudos sobre adesão a partir de base de registros nacionais, a maior

parte refere-se ao uso da terapia antirretroviral. Entretanto os mesmos estudos apontam a

necessidade de mensuração da adesão ao tratamento de outras condições, como desordens

mentais, osteoporose, AR, asma, doença de Parkinson e esclerose múltipla (Lima-Dellamora et

al, 2017). A análise da adesão à terapia medicamentosa para doenças crônicas não

transmissíveis ainda é incipiente no Brasil.

--- end of page=46 ---
## Página 48
Essas lacunas dificultam uma compreensão adequada dos desafios e oportunidades

relacionados ao uso de biossimilares no país, sobretudo no âmbito do SUS. Questões como os

mecanismos de precificação e licitação pública, políticas de substituição em farmácias e o

impacto de interesses comerciais na adoção de biossimilares permanecem inexploradas. Da

mesma forma, não foram encontrados dados consolidados sobre os desafios da implementação

de biossimilares no país, tampouco a aceitação e adesão desses medicamentos, o que dificulta

a construção de políticas públicas baseada em evidências científicas.

Diante desse cenário, torna-se estratégico o desenvolvimento de estudos que

investiguem a implementação dos biossimilares no Brasil, considerando os desafios de sua

utilização. Um maior entendimento sobre esse aspecto permitirá a revisão de políticas públicas

mais eficazes para ampliar o acesso a tratamentos biológicos, promover o uso racional de

medicamentos e garantir a sustentabilidade do sistema de saúde. Além disso, tais estudos podem

contribuir para reduzir barreiras à intercambialidade e à confiança dos profissionais e pacientes,

viabilizando uma adoção mais ampla e segura dos biossimilares no país.

--- end of page=47 ---
## Página 49
## **3. OBJETIVOS**

**3.1** **Objetivo Geral**

Desenvolver uma base de dados relacional para estudos de utilização de

medicamentos no SUS, que permita analisar a adesão ao tratamento com medicamentos

biológicos biossimilares para AR, em comparação com seus respectivos medicamentos

biológicos originadores.

**3.2** **Objetivos Específicos**

- Construir um percurso metodológico que possibilite a realização de estudos de

utilização de medicamentos do CEAF, a partir de dados públicos;

- Caracterizar a população que utiliza medicamentos biológicos biossimilares para AR

no SUS;

- Calcular a adesão ao tratamento, por meio do MPR, em 12 e 24 meses da população

que utiliza medicamentos biológicos biossimilares e seus respectivos originadores

para AR;

- Analisar a existência de diferenças na adesão ao tratamento, por meio do MPR, para

pacientes que realizaram a troca do originador pelo biossimilar em comparação aos

pacientes que sempre utilizaram o originador ou o biossimilar.

--- end of page=48 ---
## Página 50
## **4. PERCURSO METODOLÓGICO**

Trata-se de um estudo analítico de coorte retrospectiva, realizado a partir de uma

base de dados secundária de caráter populacional. O estudo tem como objetivo identificar a

adesão a medicamentos biossimilares utilizados no tratamento da AR no Brasil, no contexto do

SUS, em comparação aos respectivos medicamentos originadores, considerando o período de

janeiro de 2020 a novembro de 2024.

Tendo em vista que os dados necessários para cumprimento de tal objetivo são

disponibilizados publicamente, utilizou-se dos dados do SIA/SUS para construção da base. Os

dados de dispensação do CEAF são enviados ao SIA/SUS por meio do instrumento de registro

APAC (Autorização de Procedimentos Ambulatoriais), o qual é considerado uma das mais

importantes fontes de informações sobre dispensação do Brasil .

Os dados do SIA-SUS são disseminados publicamente pelo DATASUS de forma

fragmentada, em diferentes arquivos. Aqueles de maior interesse para a pesquisa

farmacoepidemiológica são: (i) o arquivo de produção ambulatorial (PA), que reúne as

informações de todos os procedimentos ambulatoriais realizados pelos estabelecimentos

brasileiros que prestam serviços ao SUS e, (ii) aquele que reúne apenas os procedimentos

ambulatoriais referentes aos medicamentos do CEAF (APAC-M). Uma limitação importante

desses dados diz respeito à unidade de registros, a qual é comumente disseminada em arquivos

focados no número de procedimentos faturados e não de pacientes. Assim, a condução de

Estudos de Utilização de Medicamentos (EUM) exige uma série de transformações dos dados

disseminados de modo a viabilizar os objetivos da pesquisa .

Tendo em vista a necessidade de tratamento prévio dos dados do SIA-SUS como

fonte de informações buscou-se na literatura as distintas formas de obtenção desses dados de

forma que seja possível a construção de uma coorte retrospectiva que permite alcançar os

--- end of page=49 ---
## Página 51
objetivos propostos nesta Tese.

Foi identificado que há um número crescente de publicações que utilizam os

arquivos de produção ambulatorial para inferir sobre a dispensação e uso de medicamentos no

Brasil; porém carentes de detalhamento metodológico quanto à seleção e tratamento dos dados

analisados. Apesar das fragilidades identificadas serem marcantes, em especial se considerado

- arquivo APAC-M, não foram encontrados outros estudos que tenham apresentado ou

discutido tais questões como potenciais limitações à análise destes dados.

As publicações realizadas a partir dos dados do SIA-SUS, sejam voltadas a estudos

de EUM, à estimativa do número de usuários ou à análise de impacto orçamentário de

medicamentos no SUS, apresentam uma limitação recorrente: frequentemente não é informado

qual arquivo serviu de base para a análise. Mesmo nos casos em que se declara a utilização do

arquivo APAC-M, raramente são explicitadas suas restrições. Essa omissão gera incertezas

sobre a validade dos resultados obtidos a partir desses conjuntos de dados (Oliveira et al, 2023;

Duarte, 2022; Fulone et al, 2021; Faleiros et al, 2022; Passos et al, 2021; Santos et al, 2021;

Schneiders et al, 2016; Silva et al, 2011). Tais limitações também foram encontradas nas

publicações que utilizaram o SIA-SUS para discorrer sobre o tratamento medicamentoso da AR

.

Para alcance dos objetivos desta Tese, a utilização de apenas um dos arquivos de

disseminação disponibilizados pelo DATASUS não era viável, pois a APAC-M possui o

número do CNS decodificado, o qual é fundamental para realização da coorte, mas não possui

a quantidade dispensada de cada medicamento, necessária para cálculo do MPR. Ao mesmo

tempo, os arquivos PA possuem a quantidade dispensada, mas não possui o CNS decodificado.

A disponibilidade de tais dados nos distintos arquivos estão demonstrados no Quadro 1. Desta

forma, foi necessário a realização de um _linkage_ determinístico para agregar tais dados em uma

única base de dados.

--- end of page=50 ---
## Página 52
**Quadro 1:** Variáveis de interesse de acordo com os arquivos disponibilizados pelo Sistema de Informações
Ambulatoriais do SUS (SIA-SUS).

**Nome da variável no**

**arquivo PA**

**Descrição da variável**

_Relacionadas ao usuário_

**Nome da variável no**

**arquivo APAC-M**

Número do CNS codificado AP_CNSPCN
Idade (anos) AP_NUIDADE PA_IDADE

Código da idade AP_COIDADE
Sexo AP_SEXO PA_SEXO

Raça/Cor AP_RACACOR PA_RACACOR

Etnia AP_ETNIA PA_ETNIA

Peso (kg) AM_PESO
Altura (cm) AM_ALTURA
Código da Nacionalidade AP_UFNACIO

Código Unidade de Federação e do
Município de Residência

AP_MUNPCN PA_MUNPCN

CEP AP_CEPPCN
_Relacionadas ao tratamento_

Código do Estabelecimento no
CNES do médico que prescreveu o
medicamento no LME

AP_UNISOL

Data da prescrição no LME AP_DTSOLIC Código do medicamento na
AP_PRIPAL PA_PROC_ID
SIGTAP dispensado

Código da CID-10 AP_CIDPRI PA_CIDPRI

Competência da dispensação do
medicamento (mês/ano)

AP_CMP PA_CMP

Quantidade dispensada do

- PA_QTDPRO
medicamento informada pela SES

Quantidade dispensada do
medicamento informada pela SES
e aprovada pelo Ministério da
Saúde

- PA_QTDAPR

Indicador de Óbito AP_OBITO PA_OBITO
_Relacionadas_ _ao_ _procedimento_
_administrativo_

Código da Unidade de Federação
que dispensou o medicamento

Código do Estabelecimento no
CNES que dispensou medicamento

Número da APAC

Número APAC Anterior

Valor Total da APAC Aprovado

Competência do envio da
informação pela SES

AP_GESTAO PA_GESTAO

AP_CODUNI PA_CODUNI

AP_AUTORIZ PA_AUTORIZ

AP_APACANT

AP_VL_AP PA_VALAPR

AP_MVM PA_MVM

--- end of page=51 ---
## Página 53
A primeira etapa compreendeu o download de 5.991 arquivos de dados do SIA

SUS (3.342 referentes à PA, e 2.759 à APAC-M). Cada arquivo representa a produção

ambulatorial de um estado brasileiro em um determinado mês. O download foi realizado

diretamente do repositório de dados do DATASUS, a partir de conexão FTP

(ftp.datasus.gov.br), abrangendo todas as unidades federativas e os dados enviados pelas

Secretarias Estaduais ao MS no período de janeiro de 2013 até junho de 2022. Todos os

arquivos foram acessados no formato DBC e somaram 2,9 terabytes de dados. Em seguida,

foram descompactados para o formato DBF a partir do uso do programa Tabwin oferecido pelo

próprio DATASUS.

A segunda etapa compreendeu a conversão dos arquivos DBF para o formato .SAV,

e sua posterior unificação, tendo como resultado dois arquivos independentes: PA e APAC-M.

Para o arquivo PA foram considerados apenas os registros que se referiam aos procedimentos

relacionados aos medicamentos do CEAF (procedimentos que iniciam com a numeração

“0604”, conforme a Tabela de Procedimentos, Medicamentos e OPM do SUS), através de filtro

aplicado à variável “PA_PROC_ID”. Em ambos os arquivos (PA e APAC-M) foram mantidos

apenas os registros cuja competência compreendia o período entre janeiro de 2013 e março de

2022 (filtros aplicados às variáveis PA_CMP e AP_CMP, respectivamente). Houve o recorte

para março de 2022, visto que as Secretarias Estaduais possuem até três meses após o registro

da dispensação para o envio do arquivo ao SIA-SUS.

Durante a construção do _linkage_, foi observado que o número de registros nos

arquivos PA relacionados aos medicamentos do CEAF eram muito superiores ao número de

casos nos arquivos APAC-M. Embora fosse intuitivo assumir que o arquivo APAC-M esteja

contido no arquivo PA, essa parecia não ser uma verdade.

Nesse aspecto, foi necessário elucidar de forma meticulosa a motivação de tal

diferença, pois influenciaria diretamente os resultados desta Tese. A literatura científica não

--- end of page=52 ---
## Página 54
mencionava tais limitações, tampouco mencionava o motivo da escolha dos arquivos APAC

M em detrimento aos arquivos PA.

A única forma de elucidação de tais diferenças foram obtidas a partir de contato

telefônico com técnicos da Coordenação-Geral de Sistemas de Informação do MS. Tal obtenção

de informações foi fundamental para compreensão dos distintos arquivos e indicação de

material documental que subsidiasse tais alegações. Entretanto, esses materiais descreveram as

diferenças de registro entre os arquivos de forma sutil. Desta forma, houve a necessidade de

contato com profissional da área responsável pela Coordenação-Geral contatada para que fosse

possível o andamento desta Tese.

O SIA-SUS propõe-se ao registro e acompanhamento das ações de saúde, bem

como ao controle orçamentário e financeiro das mesmas, exigindo que o sistema permita

consultas tanto a nível dos usuários atendidos quanto a nível de ações executadas e processos

. O arquivo APAC-M, por exemplo, inclui o Cartão Nacional de Saúde (CNS) do

usuário de forma codificada (anonimizada), contudo não inclui, o registro de todos os

medicamentos que são dispensados a um usuário. No arquivo PA não consta o CNS do usuário,

porém inclui o registro de todos os medicamentos dispensados ao usuário .

Soma-se o fato de que a base de dados utilizada possui caráter contábil, sendo focada no

processamento em relação ao medicamento e não no indivíduo.

Além do mais, dos poucos estudos que mencionam os arquivos

utilizados,utilizaram os arquivos APAC-M, que estão subestimados. Assim, para além da

construção da base de dados para análise comparativa de medicamentos biológicos originadores

e biossimilares, tornou-se oportuno a elaboração do primeiro artigo da Tese que versa sobre tais

limitações e propõe uma superação para que futuros EUM utilizem tais dados da forma mais

precisa possível.

--- end of page=53 ---
## Página 55
Como forma de contornar as fragilidades reveladas, para alcance inicial dos

objetivos desta Tese, inicialmente, propõe-se a construção de uma base de dados relacional:

BEM-SUS. Além de representar o total real de procedimentos efetivamente executados pelo

CEAF, permite a realização de análises de dados considerando duas unidades de observação

distintas: medicamentos e usuários. Explica-se: embora o arquivo PA seja preferido para

análises de medicamentos do CEAF, esse não traz informação acerca do número do CNS de o

usuário; já o arquivo APAC-M o traz, permitindo que sejam realizadas análises tendo o usuário

como unidade de observação. Assim, relacionando os dois arquivos PA e APAC-M constrói-se

um conjunto de dados pelo qual podem ser realizadas análises farmacoepidemiológicas,

incluindo coortes retrospectivas. Iniciativas de integração de bases de dados do DATASUS já

tem sido propostas, mas com escopos distintos, como o SISONCO e a base nacional de dados

de Terapia Renal Substitutiva, que inclui dados identificados (Soares; Silva, 2013; Souza;

Freire; Almeira, 2010; Cherchiglia et al, 2007).

Foram selecionadas apenas as variáveis de interesse para EUM de ambos os

arquivos (PA e APAC-M). Em seguida, foram excluídos os registros duplicados do arquivo

APAC-M; foram considerados duplicados os registros cujos dados apresentados para as

variáveis número de autorização da APAC (AP_AUTORIZ e PA_AUTORIZ), mês de

dispensação do medicamento (AP_CMP e PA_CMP) e mês de envio dos dados pela SES

(AP_MVM e PA_MVM) eram iguais. Por fim, a BEM-SUS foi construída a partir da inclusão

do CNS do usuário, disponível no arquivo APAC-M, no arquivo PA (Figura 1). A inclusão do

CNS do usuário foi realizada a partir de relacionamento determinístico de dados, tendo como

variáveis identificadoras de caso (chave primária) as mesmas que foram utilizadas para a

exclusão de duplicatas . Para cada codificação distinta do CNS obtido,

considerou-se um usuário distinto.

--- end of page=54 ---
## Página 56
Os softwares Excel® e _Statistical Package for the Social Sciences_ ® (SPSS), versão

29.0, foram utilizados para construção do banco de dados e para realização das análises

descritivas. A principais sintaxes utilizadas estão apresentadas no Apêndice I.

Desta forma, **o Artigo 1** desta Tese descreve o método empregado, as limitações e

- impacto no subrregistro ao utilizar apenas um dos tipos de arquivos de disseminação

disponibilizados pelo DATASUS para EUM no âmbito do CEAF. O estudo analisou dados de

dispensação em nível nacional de 2013 a 2022. Tal artigo também descreve metodologicamente

a construção da BEM-SUS para que haja correta análise de dados de dispensação de

medicamentos do CEAF e norteie futuros estudos que utilizarem dados do SIA/SUS.

Isto posto, a partir da construção da BEM-SUS foi possível viabilizar a realização

de uma coorte retrospectiva com os dados do CEAF para analisar o uso de medicamentos

biológicos biossimilares e originadores para AR no âmbito do SUS.

O **Artigo 2** constituirá na análise da persistência de uso entre medicamentos

biológicos e biossimilares na AR, cujo método está descrito a seguir.

--- end of page=55 ---
## Página 57
## **5. REFERÊNCIAS BIBLIOGRÁFICAS**

Acurcio FA, Machado MA, Moura CS, Ferre F, Guerra AA Jr, Andrade EI, Cherchiglia
ML, Rahme E. Medication Persistence of Disease-Modifying Antirheumatic Drugs and
Anti-Tumor Necrosis Factor Agents in a Cohort of Patients With Rheumatoid Arthritis in
Brazil. Arthritis Care Res (Hoboken). 2016 Oct;68(10):1489-96. doi: 10.1002/acr.22840.
Epub 2016 Aug 19.

Acurcio F de A, Brandão CMR, Guerra Júnior AA, Cherchiglia ML, Andrade IG, Almeida
AM, et al. Perfil demográfico e epidemiológico dos usuários de medicamentos de alto custo
no Sistema Único de Saúde. _Rev Bras Estud_ _Popul_ 2009;26:263–82.

Alnaqbi KA, Bellanger A, Brill A, Castañeda-Hernández G, Clopés Estela A, Delgado
Sánchez O, García-Alfonso P, Gyger P, Heinrich D, Hezard G, Kakehasi A, Koehn C,
Mariotte O, Mennini F, Mayra Pérez-Tapia S, Pistollato M, Saada R, Sasaki T, Tambassis
G, Thill M, Werutsky G, Wilsdon T and Simoens S (2023) An international comparative
analysis and roadmap to sustainable biosimilar markets. Front. Pharmacol. 14:1188368.

Almeida, MH. Aderência dos pacientes com leucemia mielóide crônica à terapia com
inibidores de tirosino quinase. _Tese (doutorado),_ Universidade Estadual de Campinas,
Faculdade de Ciências Médicas; 2013; 2013.

Andrade SE, Kahler KH, Frech F, Chan KA. Methods for evaluation of medication
adherence and persistence using automated databases. _Pharmacoepidemiol Drug Saf_
2006;15:565–74.

Barbier L, Simoens S, Vulto A, Huys I. European Stakeholder Learnings Regarding
Biosimilars: Part II—Improving Biosimilar Use in Clinical Practice. _Biodrugs_ 2020:797–
808.

Bemt BVD van den, Zwikker H, Ende CVD van den. Medication adherence in patients with
rheumatoid arthritis: a critical appraisal of the existing literature. _Expert Rev Clin Immunol_
2012:337–51.

Birck MG, Ferreira R, Curi M, Krueger WS, Julian GS, Liede A. Real-world treatment
patterns of rheumatoid arthritis in Brazil: analysis of DATASUS national administrative
claims data for pharmacoepidemiology studies (2010–2020). _Sci Rep_ 2023.

Brasil, Ministério da Saúde/ Secretaria de Atenção à Saúde/ Departamento de Regulação,
Avaliação e Controle/Coordenação Geral de Sistemas de Informação. Sistemas de
Informação da Atenção à Saúde: Contextos Históricos, Avanços e Perspectivas no SUS

[Internet]. 2009. Disponível em:
[http://www1.saude.rs.gov.br/dados/1273242960988Manual_Operacional_SIA2010.pdf.](http://www1.saude.rs.gov.br/dados/1273242960988Manual_Operacional_SIA2010.pdf)

Brasil. Ministério da Saúde/ Secretaria de Atenção à Saúde/ Departamento de Regulação,
Avaliação e Controle/Coordenação Geral de Sistemas de Informação. Sistemas de

--- end of page=56 ---
## Página 58
Informação da Atenção à Saúde: Contextos Históricos, Avanços e Perspectivas no SUS
2009.

Brasil. Ministério da Saúde. Agência Nacional de Vigilância Sanitária. Resolução RDC no
55, de 16 de dezembro de 2010. Dispõe sobre o registro de produtos biológicos novos e
produtos biológicos e dá outras providências. Diário Oficial da União, Poder Executivo,
Brasília, DF, 17 de dezembro de 2010.

Brasil. Ministério da Saúde. Portaria Conjunta SAES/SCTIE/MS no 16 de 03 de setembro
de 2021. Aprova o Protocolo Clínico e Diretrizes Terapêuticas da Artrite Reumatoide e da
Artrite Idiopática Juvenil. 2021. Diário Oficial da União, Poder Executivo, Brasília, DF, 10
de setembro de 2021.

Brasil. Ministério da Saúde. Portaria de Consolidação no 2 de 28 de setembro de 2017.
Consolidação das normas sobre as políticas nacionais de saúde do Sistema Único de Saúde.
Diário Oficial da União, Poder Executivo, Brasília, DF, 03 de outubro de 2017a.

Brasil. Ministério da Saúde. Portaria de Consolidação no 2 de 28 de setembro de 2017.
Consolidação das normas sobre o financiamento e a transferência dos recursos federais para
as ações e os serviços de saúde do Sistema Único de Saúde. Diário Oficial da União, Poder
Executivo, Brasília, DF, 03 de outubro de 2017a.

Brasil. Ministério da Saúde. Relatório do Grupo de Trabalho para discussão e formulação
da Política Nacional de Medicamentos Biológicos no âmbito do Sistema Único de Saúde.
Brasília, 2018. Disponível em: [https://www.bioredbrasil.com.br/wp-](https://www.bioredbrasil.com.br/wp-content/uploads/2022/09/Relatorio-final-GT-Bio-1-1.pdf)
[content/uploads/2022/09/Relatorio-final-GT-Bio-1-1.pdf](https://www.bioredbrasil.com.br/wp-content/uploads/2022/09/Relatorio-final-GT-Bio-1-1.pdf) Acesso em 10 de janeiro de 2025.

Brasil. Ministério da Saúde. Secretaria de Ciência, Tecnologia, Inovação e Insumos
Estratégicos em Saúde. Departamento de Assistência Farmacêutica e Insumos Estratégicos.
Coordenação-Geral do Componente Especializado da Assistência Farmacêutica. Nota
Informativa no 5/2022-CGCEAF/DAF/SCTIE/MS 2022b.

Brasil. Ministério da Saúde. Secretaria de Ciência, Tecnologia, Inovação e Insumos
Estratégicos em Saúde. Departamento de Assistência Farmacêutica e Insumos Estratégicos.
Coordenação-Geral do Componente Especializado da Assistência Farmacêutica. Nota
Técnica n 484/2019-CGCEAF/DAF/SECTICS/MS 2019a.

Brasil. Ministério da Saúde. Secretaria de Ciência, Tecnologia, Inovação e Insumos
Estratégicos em Saúde. Departamento de Assistência Farmacêutica e Insumos Estratégicos.
Coordenação-Geral do Componente Especializado da Assistência Farmacêutica. Nota
Técnica no 655/2019-CGCEAF/DAF/SCTIE/MS, 2019b.

Brasil. Ministério da Saúde. Secretaria de Ciência, Tecnologia, Inovação e Insumos
Estratégicos em Saúde. Departamento de Assistência Farmacêutica e Insumos Estratégicos.
Coordenação-Geral do Componente Especializado da Assistência Farmacêutica. Ofício
Circular no 14/2022/CGCEAF/DAF/SCTIE/MS 2022a.

Brasil. Ministério da Saúde. Secretaria de Ciência, Tecnologia, Inovação e Insumos
Estratégicos em Saúde. Departamento de Assistência Farmacêutica e Insumos Estratégicos.
Coordenação-Geral do Componente Especializado da Assistência Farmacêutica.

--- end of page=57 ---
## Página 59
Solicitação de informações dos medicamentos biológicos atualmente disponíveis no SUS Pedido 25072042787202440 2024. Brasília, 1o de agosto de 2024. Disponível em:
[https://buscalai.cgu.gov.br/BuscaAvancada/BuscaAvancada?handler=Busca. Acesso em](https://buscalai.cgu.gov.br/BuscaAvancada/BuscaAvancada?handler=Busca)
07 de setembro de 2024.

Brasil. Ministério da Saúde. Secretaria-Executiva. DATASUS. Disseminação de dados em
saúde Sistema de Informações Ambulatoriais do SUS – SIASUS. Informe Técnico. Brasília,
2019c.

Buendgens FB, Blatt CR, Marasciulo ACE, Leite SN, Farias MR. Estudo de custo-análise
do tratamento da artrite reumatoide grave em um município do Sul do Brasil. Cad Saúde
Pública [Internet]. 2013;29:s81–91.

Chhabra H, Mouslim MC, Kashiramka S, Rathore AS. Dynamics of biosimilar uptake in
emerging markets. Expert Opin Biol Ther. 2022 Jun;22(6):679-688. doi:
10.1080/14712598.2022.2076557. Epub 2022 May 22

Cherchiglia ML, Guerra Júnior AA, Andrade EIG, Machado CJ, Acúrcio F de A, Meira
Júnior W, et al. A construção da base de dados nacional em Terapia Renal Substitutiva
(TRS) centrada no indivíduo: aplicação do método de linkage determinístico-probabilístico.
_Rev Bras Estud Popul_ 2007;24:163–7.

Cobilinschi Claudia, Opriș-Belinski D, Codreanu C, Ionescu R, Mihailov C, Pârvu M, et al.
SAT0688 Patient state of knowledge on biosimilars – do physicians need to improve
education skills? _Ann Rheum Dis_ 2019:1446–7.

Coeli C, Saraceni V, Medeiros PM, Santos HP da S, Guillen LCT, Alves LGSB, et al.
Record linkage under suboptimal conditions for data-intensive evaluation of primary care
in Rio de Janeiro, Brazil. _BMC Med Inform Decis Mak_ 2021.

Costa J de O, Almeida AM, Guerra A, Cherchiglia ML, Andrade E, Acurcio F de A.

[Treatment of rheumatoid arthritis in the Brazilian Unified National Health System:
expenditures on infliximab compared to synthetic disease-modifying anti-rheumatic drugs,
2003-2006]. _Cad Saude Publica_ 2014:283–95.

Dabés CGES, Almeida A, Acurcio F. [Non-adherence to biological therapy in patients with
rheumatic diseases in the Brazilian Unified National Health System in Minas Gerais State,
Brazil]. _Cad Saude Publica_ 2015:2599–609.

De Cock D, Dyball S, Kearsley-Fleet L, Watson K, Hyrich K, BSRBR-RA contributors
group. 241 Profiling rheumatoid arthritis biosimilar switchers: data from the British
Society for Rheumatology Biologics Register for Rheumatoid Arthritis. _Rheumatology_
2018;57:key075.465.

Ding Q, Hu W, Wang R, Yang Q, Zhu M, Li M, et al. Signaling pathways in rheumatoid
arthritis: implications for targeted therapy. _Signal Transduct Target Ther_ 2023 Feb
17;8(1):68.

--- end of page=58 ---
## Página 60
Duarte GV, Esteves de Carvalho AV, Romiti R, Gaspar A, Gomes de Melo T, Soares CP,
et al. Generalized pustular psoriasis in Brazil: A public claims database study. _JAAD_ _Int_
2022;6:61–7.

El-Gabalawy H, Guenther LC, Bernstein CN. Epidemiology of Immune-Mediated
Inflammatory Diseases: Incidence, Prevalence, Natural History, and Comorbidities. _J_
_Rheumatol_ Suppl 2010;85:2–10.

England BR, Smith BJ, Baker NA, Barton JL, Oatis CA, Guyatt G, et al. 2022 American
College of Rheumatology Guideline for Exercise, Rehabilitation, Diet, and Additional
Integrative Interventions for Rheumatoid Arthritis. _Arthritis Care Res_ 2023;75:1603–15.

Fatel K de O, Rover MRM, Mendes S, Leite SN, Storpirtis S. Challenges in the management
of high-priced drugs in the SUS: evaluation of Pharmaceutical Policy in São Paulo, Brazil.
_Cienc Saude Coletiva_ 2021:5481–98.

Faleiros DR, Nunes da Silva E, Santos AC, Godman BB, Goncalves Pereira R, Guerra
Junior AA. Adoption of new therapies in the treatment of Hepatitis: a verification of the
accuracy of budget impact analysis to guide investment decisions. _Expert Rev_
_Pharmacoecon Outcomes Res_ 2022;22:927–39.

Feagan, B.G., Marabani, M., Wu, J.J. et al. The Challenges of Switching Therapies in an
Evolving Multiple Biosimilars Landscape: A Narrative Review of Current Evidence. Adv
Ther 37, 4491–4518 (2020).

Fernandes V, Assis TM de, Queiroz CC, Figueiredo PPR de, Oliveira RU, silva NDD. Use
of biological therapies in rheumatoid arthritis management: a comparison between the main
worldwide and brazilian recommendations. _Rev Bras Reumatol_ 2011:220–30.

Forbes CA, Deshpande, Sohan, Sorio-Vilela, Francesc, Kutikova, Lucie, Duffy,Steven,
Gouni-Berthold,Ioanna, et al. A systematic literature review comparing methods for the
measurement of patient persistence and adherence. _Curr Med Res Opin_ 2018;34:1613–25.

Fraenkel L, Bathon JM, England BR, St Clair EW et al. 2021 American College of
Rheumatology Guideline for the Treatment of Rheumatoid Arthritis - _Arthritis Care Res_
_(Hoboken)._ 2021 Jul;73(7):924-939.

Fulone I, Silva MT, Lopes LC. Switching Between Second-Generation Antipsychotics in
Patients with Schizophrenia and Schizoaffective Disorder: 10-Year Cohort Study in Brazil.
_Front Pharmacol_ 2021;12.

Gao Y, Zhang Y, Liu X. Rheumatoid arthritis: pathogenesis and therapeutic advances.
_MedComm_ 2024;5:e509.

Gomes EBP, Rosseto R, Pinheiro L, Hasenclever L, Paranhos J. Desenvolvimento de
Biossimilares no Brasil. _Front J Soc Technol Environ Sci_ 2016;5:31–42.

Gwadry-Sridhar FH, Manias E, Zhang Y, Roy A, Yu-Isenberg K, Hughes DA, et al. A
framework for planning and critiquing medication compliance and persistence research
using prospective study designs. _Clin Ther_ 2009;31:421–35.

--- end of page=59 ---
## Página 61
Guerra Junior AA, Pereira RG, Gurgel EI, Cherchiglia M, Dias LV, Ávila JD, et al. Building
the National Database of Health Centred on the Individual: Administrative and
Epidemiological Record Linkage - Brazil, 2000-2015. _Int J Popul Data Sci_ 2018;3:446.

Guerra LD da S, Silva EP da, Carnut L. Intercambialidade e aspectos farmacoeconômicos
dos medicamentos biossimilares: uma revisão integrativa. _JMPHC J Manag Prim Health_
_Car_ e ISSN 2179-6750 2023;15:e005–e005.

Hess LM, Raebel MA, Conner DA, Malone DC. Measurement of adherence in pharmacy
administrative databases: a proposal for standard definitions and preferred measures. Ann
Pharmacother. 2006 Jul-Aug;40(7-8):1280-88. doi: 10.1345/aph.1H018

Jannah W, Khoiry QA, Alfian SD, Abdulah R. Suitability of Measures of Pharmacy-Based
Medication Adherence for Routine Clinical Use Among Patients with Chronic Diseases: A
Systematic Review. _Patient Prefer Adherence_ 2025;19:265–78.

Joplin S, van der Zwan R, Joshua F, Wong PKK. Medication Adherence in Patients with
Rheumatoid Arthritis: The Effect of Patient Education, Health Literacy, and
Musculoskeletal Ultrasound. _BioMed Res Int_ 2015;2015:150658.

Junior AJ da S dos A, Pimentel L, Castro NA de, Almeida A. O componente especializado
da assistência farmacêutica: acesso a medicamento de alto custo. _Research, Society and_
_Development_ 2022.

Júnior AGG, Pereira R, Gurgel EI, Cherchiglia M, Dias LV, Ávila J, et al. Building the
National Database of Health Centred on the Individual: Administrative and
Epidemiological Record Linkage - Brazil, 2000-2015. _Int J Popul Data_ _Sci_ 2018.

Junior HA de O, Santos JD dos, Acurcio F, Almeida A, Kakehasi A, Alvares J, et al. Poorer
functionality is related to better quality of life response following the use of biological
drugs: 6-month outcomes in a prospective cohort from the Public Health System (Sistema
Único de Saúde), Minas Gerais, Brazil. _Expert Rev Pharmacoecon Outcomes Res_
2015:403–12.

Kim J, Arias J, Gavura S. National and International Policies on the Use of Biosimilars: An
Environmental Scan. _Can J Health Technol_ 2024.

Kovitwanichkanont T, Raghunath S, Wang D, Kyi L, Pignataro S, Morton S, et al. Who is
afraid of biosimilars? Openness to biosimilars in an Australian cohort of patients with
rheumatoid arthritis. _Intern Med J_ 2020 Mar;50(3):374-377.

Kumar S, R K. The Biosimilar Revolution: Assessing the European Union’s Approach to
Biosimilarity, Interchangeability, Patient Access, and Its Market Analysis. _Cureus_ 2024
Aug 29;16(8):e68103.

Leache L, Gutiérrez M, Tirapu B, Preciado J. Interchange of biosimilar medicines:
effective, safe and efficient. _Bol Inf Farmacoter Navar_ 2022.

--- end of page=60 ---
## Página 62
Leal LF, Osorio-de-Castro CGS, Souza LJC de, Ferre F, Mota DM, Ito M, et al. Data
Sources for Drug Utilization Research in Brazil—DUR-BRA Study. _Front Pharmacol_
2022;12.

Lima-Dellamora E da C, Osorio-de-Castro CGS, Madruga LG dos SL, Azeredo TB.
Utilização de registros de dispensação de medicamentos na mensuração da adesão: revisão
crítica da literatura. _Cad Saúde Pública_ 2017;33:e00136216.

Lima-Dellamora E da C, Caetano R, Osorio-de-Castro CGS. Dispensação de medicamentos
do componente especializado em polos no Estado do Rio de Janeiro. Vol. 17, _Ciencia &_
_Saude Coletiva_ 2012;17(9):2387–96.

Luttropp K, Dalén J, Svedbom A, Dozier M, Black CM, Puenpatom A. Real-World Patient
Experience of Switching Biologic Treatment in Inflammatory Arthritis and Ulcerative
Colitis – A Systematic Literature Review. _Patient Prefer Adherence_ 2020;14:309–20.

Madenidou A-V, Jeffries A, Varughese S, Jones S, Sari-Kouzel H, Veevers H, et al.
Switching patients with inflammatory arthritis from Etanercept (Enbrel®) to the biosimilar
drug, SB4 (Benepali®): A single-centre retrospective observational study in the UK and a
review of the literature. _Mediterr J Rheumatol_ 2019;30:69–75.

Martins A, Giordani F, Guaraldo L, Tognoni G, Rozenfeld S. Adverse drug events identified
in hospitalized patients in Brazil by International Classification of Diseases (ICD-10) code
listings. _Cad Saude Publica_ 2018:e00222417.

Martins NFF, Abreu DPG, Silva BT da, Semedo DS dos RC, Pelzer MT, Ienczak FS.
Functional health literacy and adherence to the medication in older adults: integrative
review. Rev Bras Enferm [Internet]. 2017Jul;70(4):868–74.

Mega T, Silva R. Expenditure of biological drugs for rheumatoid arthritis treatment in the
Brazilian public health system. _Rev Saúde Pública_ 2023.

Moita B, Robalo J, Duarte A, Santana R. A utilização de fontes administrativas de dados na
estimação da adesão terapêutica aos antagonistas dos recetores da angiotensina. _Rev Port_
_Saúde Pública_ 2016;34:20–9.

Montastruc J-L, Benevent J, Montastruc F, Bagheri H, Despas F, Lapeyre-Mestre M, et al.
What is pharmacoepidemiology? Definition, methods, interest and clinical applications.
_Therapie_ 2019;74:169–74.

Moore N, Blin P, Droz C. Pharmacoepidemiology. _Handb Exp Pharmacol_ 2019;260:433–
51.

Moreira AJ, Prata WM, Acúrcio F de A, Guerra A, Álvares-Teodoro J. PP75 Treatment Of
Rheumatoid Arthritis In The Single Health System: Profile Of Medication Use And
Expenses. _Int J Technol Assess Health_ _Care_ 2024:S86–S86.

Moorkens E, Vulto AG, Huys I, Dylst P, Godman B, Keuerleber S, et al. (2017) Policies
for biosimilar uptake in Europe: An overview. PLoS ONE 12(12): e0190147

--- end of page=61 ---
## Página 63
Mosegui GBG, Villar FA, Vianna CMDM, Rojas PG. Biosimilar medicine price analysis
in brazil: the antirheumatic case. _Asian J Pharm Clin Res_ 2020:170–3.

Narayanan S. SAT0094 Relationship between the Duration of Rheumatology Practice
Experience and Likelihood of Use and Perception towards Biosimilars in Rheumatoid
Arthritis Arena. _Ann Rheum Dis_ 2014:624–624.

Neto AV de S, Souza M de O, Andrade GF. Biofármacos usados para o tratamento de artrite
reumatoide: uma revisão de literatura: Biopharmaceuticals used in the treatment of
rheumatoid arthritis: a literature review. _Health Biosci_ 2022;3:5–29.

Neto PTPF, Nunes PHC, Vargas M. [Interchangeability of biological products in the
Brazilian Unified National Health System (SUS): the main regulatory challenges]. _Cad_
_Saude Publica_ 2019:e00053519.

Odinet JS, Day CE, Cruz JL, Heindel GA. The Biosimilar Nocebo Effect? A Systematic
Review of Double-Blinded Versus Open-Label Studies. _J Manag Care Spec Pharm_ 2018.

Oliveira ALB, Lima EC, Campos M, Luiza V. Drugs for rheumatoid arthritis provided by
the Unified Health System in 2019 in Brazil: a cohort study. _Ciênc Amp Saúde Coletiva_
2023.

Oliveira ALB, Lima EC, Campos M, Luiza VL. Medicamentos para artrite reumatoide
fornecidos pelo Sistema Único de Saúde em 2019 no Brasil: estudo de coorte. _Ciênc Saúde_
_Coletiva_ [2023;28:1443–56. https://doi.org/10.1590/1413-81232023285.13482022.](https://doi.org/10.1590/1413-81232023285.13482022)

Osterberg L, Blaschke T. Adherence to Medication. _N Engl J Med_ 2005;353:487–97.

Passos MMB dos, Barbosa GS, Costa MR da. Análises das autorizações de procedimentos
de alta complexidade de medicamentos para pacientes transplantados renais do Estado do
Rio de Janeiro. _Res Soc Dev_ 2021;10:e3110514522–e3110514522.

Pereira R, Dias LV, Ávila J, Santos N, Gurgel EI, Cherchiglia M, et al. Unified health
database creation: 125 million brazilian cohort from information systems of hospital,
outpatient, births, notifications and mortalities. _Int J Popul Data Sci_ 2017 Apr 19;1(1):225.

Pires F. Ambiente para extração de informação epidemiológica a partir da mineração de dez
anos de dados do Sistema Público de Saúde. _Tese (doutorado),_ Universidade de São Paulo,
Faculdade de Medicina; 2013.

Raebel MA, Schmittdiel J, Karter AJ, Konieczny JL, Steiner JF. Standardizing Terminology
and Definitions of Medication Adherence and Persistence in Research employing
Electronic Databases. _Med Care_ 2013;51:S11–21.

Rahalkar H, Sheppard A and Salek S (2021) Comparison of BRICS-TM Countries'
Biosimilar Regulatory Frameworks With Australia, Canada and Switzerland:
Benchmarking Best Practices. Front. Pharmacol. 12:711361.

--- end of page=62 ---
## Página 64
Rover MRM, Faraco EB, Vargas-Peláez CM, Colussi CF, Storpirtis S, Farias MR, et al.
Access to high-priced medicines: inequalities in the organization and the results among
Brazilian states. _Cienc Saude Coletiva_ 2021:5499–508.

Rover MRM, Vargas-Peláez CM, Farias MR, Leite SN. Da organização do sistema à
fragmentação do cuidado: a percepção de usuários, médicos e farmacêuticos sobre o
Componente Especializado da Assistência Farmacêutica. _Physis_ . 2016Apr;26(2):691–711.

Santos A, Barbosa A, Taminato A, Malbouisson I, Laredo F. Características demográficas
e utilização de recursos por pacientes com dermatite atópica no Sistema Único de Saúde
(SUS). _JBES_ - _J Bras Econ Saúde_ 2021.

Santos AB dos, Martins AR, Leitão JMS de R, Barros ÁGT de S, Cavalcante GL, Menese
CE da S, et al. Perfil fármaco epidemiológico de portadores de artrite reumatoide. _Rev_
_Eletrônica Acervo Saúde_ 2018;6(3): 9709-9725.

Santos JD dos, Júnior AGG, Silva MD da, Almeida A, Acurcio F, Álvares-Teodoro J. First
line of biological drugs in rheumatoid arthritis: a medication persistence analysis. _Expert_
_Rev Clin Pharmacol_ 2019:363–70.

Scheiman-Elazary A, Duan L, Shourt C, Agrawal H, Ellashof D, Cameron-Hay M, et al.
The Rate of Adherence to Antiarthritis Medications and Associated Factors among Patients
with Rheumatoid Arthritis: A Systematic Literature Review and Metaanalysis. _J Rheumatol_
2016:512–23.

Schneiders, Roberto Eduardo. Caracterização dos gastos do Ministério da Saúde com
medicamentos para artrite reumatoide, no âmbito do componente especializado da
assistência farmacêutica, no período de 2008 a 2009. 2012. Dissertação ( _Mestrado em_
_Ciências da Saúde_ ), Brasília: Universidade de Brasília; 2012; 2012.

Schneiders RE, Ronsoni R de M, Sarti FM, Nita ME, Bastos E de A, Zimmermann IR, et
al. Fatores associados à taxa de difusão das inovações: um estudo piloto desde a perspectiva
do Sistema Único de Saúde. _Cad Saúde Pública_ 2016;32.

Scheinberg MA, Felix PAO, Kos IA, Andrade MDA, Azevedo VF. Parceria para o
desenvolvimento produtivo com produtos biossimilares: perspectivas de acesso a produtos
biológicos no mercado brasileiro. _Einstein São Paulo_ 2018;16:eRW4175.

Silva GD, Izidoro JB, Costa JP, Rabelo FLA, Abreu AAP, Tolentino MJM, et al. 1. Fatel
K de O, Rover MRM, Mendes S, Leite SN, Storpirtis S. Challenges in the management of
high-priced drugs in the SUS: evaluation of Pharmaceutical Policy in São Paulo, Brazil.
Vol. 26 11, Ciencia & saude coletiva 2021. p. 5481–98.

Silva GD, Izidoro JB, Costa JP, Rabelo FLA, Abreu AAP, Tolentino MJM, et al.
Implementação da descentralização do componente especializado em Minas Gerais. Jornal
de Assistência Farmacêutica e Farmacoeconomia 2023;1(s. 2):54.

Silva LT, Modesto A, Oliveira RA, Amaral R, Lopes FM. Hospitalizations and adverse
drug events in the Brazilian unified health system: a ten-year retrospective analysis of
routine data. _Rev Saúde Pública_ 2022.

--- end of page=63 ---
## Página 65
Silva MRR da, Santos JBR dos, Almeida AM, Alvares-Teodoro J, Kakehasi AM, Acurcio
F de A. Access to high-cost medications for psoriatic arthritis in the National Health System
in Brazil: the long path up to dispensation. _Adv rheumatol_ . 2019;59:48

Silva GD da, Acúrcio F de A, Cherchiglia ML, Guerra Júnior AA, Andrade EIG.
Medicamentos excepcionais para doença renal crônica: gastos e perfil de utilização em
Minas Gerais, Brasil. _Cad Saúde Pública_ 2011;27:357–68.

Soares C, Silva GA. Uso de registros de assistência farmacêutica do Sistema de Informações
Ambulatorial para avaliação longitudinal de utilização e adesão a medicamentos. _Cad_
_Saúde Coletiva_ 2013;21:245–52.

Souza RC de, Freire SM, Almeida RT de. Sistema de informação para integrar os dados da
assistência oncológica ambulatorial do Sistema Único de Saúde. _Cad Saúde Pública_
2010;26:1131–40.

Smolen JS, Landewé RBM, Bergstra SA, Kerschbaumer A, Sepriano A, Aletaha D, et al.
EULAR recommendations for the management of rheumatoid arthritis with synthetic and
biological disease-modifying antirheumatic drugs: 2022 update. _Ann Rheum Dis_
2023;82:3–18.

Tavares NUL, Bertoldi AD, Mengue SS, Arrais PSD, Luiza VL, Oliveira MA, et al.. Factors
associated with low adherence to medicine treatment for chronic diseases in Brazil. Rev
Saúde Pública [Internet]. 2016;50:10s.

Todoerti M, Favalli EG, Iannone F, Olivieri I, Benucci M, Cauli A, et al. Switch or swap
strategy in rheumatoid arthritis patients failing TNF inhibitors? Results of a modified Italian
Expert Consensus 2018. _Rheumatology_, 2018:57(7):vii42–vii53.

Trifirò G, Marcianò I, Ingrasciotta Y. Interchangeability of biosimilar and biological
reference product: updated regulatory positions and pre- and post-marketing evidence.
_Expert Opin Biol Ther_ 2018:309–15.

Tundia N, Kotze P, Serrano JR, Abreu MM de, Skup M, Macaulay D, et al. Economic
impact of expanded use of biologic therapy for the treatment of rheumatoid arthritis and
Crohn’s disease in Argentina, Brazil, Colombia, and Mexico. _J Med Econ_ 2016:1187–99.

Vrijens B, Geest S, Geest S, Hughes D, Przemyslaw K, Demonceau J, et al. A new
taxonomy for describing and defining adherence to medications. _Br J Clin Pharmacol_
2012:691–705.

Waller J, Sullivan E, Piercy J, Black C, Kachroo S. Assessing physician and patient
acceptance of infliximab biosimilars in rheumatoid arthritis, ankylosing spondyloarthritis
and psoriatic arthritis across Germany. _Patient Prefer Adherence_ 2017:519–30.

Wiens A, Grochocki MHC, Pontarolli DRS, Venson R, Correr C, Pontarolo R. Perfil dos
usuários de anticitocinas disponibilizadas pelo Sistema Único de Saúde no estado do Paraná
para o tratamento da artrite reumatoide. _Rev Bras Reumatol_ 2012:208–13.

--- end of page=64 ---
## Página 66
World Health Organization- WHO. Adherence to Long-Term Therapies: Evidence for
Action 2003. Disponível em: [https://iris.who.int/handle/10665/42682. Acesso em 10 de](https://iris.who.int/handle/10665/42682)
janeiro de 2025.

Wu D, Luo Y, Li T, Zhao X, Lv T, Fang G, et al. Systemic complications of rheumatoid
arthritis: Focus on pathogenesis and treatment. _Front Immunol_ 2022;13:1051082.

Yaohao P, Mation LF. O Desafio do pareamento de grandes bases de dados : mapeamento
de métodos de record linkage probabilístico e diagnóstico de sua viabilidade empírica.
_IPEA-_ _Texto_ _para_ _discussão_, 2018. Disponível em:
[https://repositorio.ipea.gov.br/bitstream/11058/8705/1/td_2420.pdf. Acesso em 04 de](https://repositorio.ipea.gov.br/bitstream/11058/8705/1/td_2420.pdf)
agosto de 2022.

Zureik M, Cuenot F, Bégaud B. Pharmacoepidemiology and public decision. _Therapie_
2023;78:549–51.

--- end of page=65 ---
## Página 67
## **6. ARTIGO 1**

Artigo publicado na Revista Ciência & Saúde Coletiva, Ciência & Saúde Coletiva, v.

31, n. 1, p. e14212025, jan. 2026. https://doi.org/10.1590/1413-81232026311.14212025

[Disponível em: https://www.scielo.br/j/csc/a/JtQ5mnRsKC8jcmYp5VF845d/?lang=pt](https://www.scielo.br/j/csc/a/JtQ5mnRsKC8jcmYp5VF845d/?lang=pt)

**Base Relacional para Estudos de Utilização de Medicamentos (EUM) no Brasil: Análise e**
**Integração de Dados Ambulatoriais**

**Autores**
**Roberto Eduardo Schneiders** **[1,2* ]**

ORCID: 0000-0003-0135-2844
roberto.eduardo@saude.gov.br

**Andréia Turmina Fontanella** ****
ORCID: 0000-0003-0455-9429
00225312@ufrgs.br

**Ivan Ricardo Zimmermann** ****
ORCID: 0000-0001-7757-7519
ivan.zimmermann@unb.br

**Sotero Serrate Mengue** ****
ORCID: 0000-0002-3349-8541
00004640@ufrgs.br

1 Coordenação-Geral do Componente Especializado da Assistência Farmacêutica.
Departamento de Assistência Farmacêutica. Ministério da Saúde
2 Programa de Pós-Graduação em Epidemiologia. Faculdade de Medicina. Universidade
Federal do Rio Grande do Sul. Porto Alegre, RS, Brasil
3 Faculdade de Ciências da Saúde. Universidade de Brasília. Brasília, DF, Brasil
*Autor para correspondência
Endereço: Esplanada dos Ministérios, Bloco G, Sobreloja, Brasília-DF.
E-mail: roberto.eduardo@saude.gov.br

**TÍTULO EM ESPANHOL**

--- end of page=66 ---
## Página 68
Base de Datos Relacional para Estudios de Utilización de Medicamentos (EUM) en Brasil:
análisis e integración de datos ambulatórios

**TÍTULO EM INGLÊS**
Relational Database for Drug Utilization Studies (DUR) in Brazil: Analysis and Integration of
Outpatient Data

**Resumo**

O estudo objetiva criar uma base de dados relacional unificada (BEM-SUS) para análise do uso

de medicamentos do Componente Especializado da Assistência Farmacêutica (CEAF),

integrando informações de diferentes fontes de dados do SUS. Foram considerados dados de

dispensação de medicamentos do CEAF entre 2013-2022 a partir do download de 5.991

arquivos públicos do Sistema de Informações Ambulatoriais do SUS, referentes aos dados de

Produção Ambulatorial (PA) e APAC Medicamentos (APAC-M), que continham 239.125.819

e 180.692.466 registros, respectivamente. O APAC-M possui 75,6% dos registros do PA,

enquanto o PA carece de variáveis presentes nos arquivos APAC-M. A BEM-SUS foi

construída a partir dos dados da PA, com a adição dos dados do APAC-M. O relacionamento

determinístico permitiu o vínculo de 99,96% dos registros, resultando em 239.027.991 registros

de 6.431.208 diferentes usuários. Estudos de utilização de medicamentos do CEAF devem

considerar o tratamento prévio dos dados e vinculações entre os bancos de dados disponíveis.

A construção da BEM-SUS demonstra a importância de integrar diferentes fontes de dados para

a correta interpretação dos dados em estudos de utilização de medicamentos.

Descritores: Medicamentos do Componente Especializado da Assistência Farmacêutica;

Sistemas de Informação em Saúde; Uso de Medicamentos

**Resumen**

El estudio tiene como objetivo crear una base de datos relacional unificada (BEM-SUS) para

analizar la utilización de medicamentos del Componente Especializado de los Servicios

Farmacéuticos (CEAF), integrando información proveniente de distintas fuentes de datos del

Sistema Único de Salud (SUS). Se consideraron datos sobre dispensación de medicamentos del

CEAF entre 2013 y 2022, obtenidos mediante la descarga de 5.991 archivos públicos del

Sistema de Información Ambulatoria del SUS, referentes a datos de Producción Ambulatoria

(PA) y APAC Medicamentos (APAC-M), que contenían respectivamente 239.125.819 y

--- end of page=67 ---
## Página 69
180.692.466 registros. APAC-M posee el 75,6% de los registros del PA, mientras que el PA

carece de algunas variables presentes en APAC-M. BEM-SUS fue construida a partir de los

datos de PA complementados con APAC-M. El relacionamiento determinístico permitió

vincular el 99,96% de los registros, totalizando 239.027.991 registros de 6.431.208 usuarios

diferentes. Los estudios sobre utilización de medicamentos del CEAF deben considerar el

tratamiento previo de los datos y las vinculaciones entre las bases de datos disponibles. La

construcción de la base BEM-SUS evidencia la importancia de integrar diferentes fuentes de

datos para la correcta interpretación en los estudios de utilización de medicamentos.

Palabras clave: Medicamentos del Componente Especializado de los Servicios Farmacéuticos;

Sistemas de Información en Salud; Utilización de Medicamentos

**Abstract**

The study aims to create a unified relational database (BEM-SUS) for analyzing the use of

medicines from the Specialized Component of Pharmaceutical Assistance (CEAF) within the

SUS. It integrates information from different SUS data sources and considers data on CEAF

medicine dispensing from 2013 to 2022. The study is based on 5,991 public files from the SUS

Ambulatory Information System, including data on Outpatient Production (PA) and APAC

Medicines (APAC-M). The PA data contains 239,125,819 records, while the APAC-M data

contains 180,692,466 records. APAC-M accounts for 75.6% of the PA records, and PA lacks

variables in the APAC-M files. The BEM-SUS was constructed from PA data in addition to

APAC-M data. Deterministic linking allowed the matching of 99.96% of the records, resulting

in 239,027,991 records from 6,431,208 different users. The study emphasizes the importance

of prior data treatment and linkages between available databases for a correct interpretation of

the data in drug utilization studies (DUR).

Key Words: Drugs from the Specialized Component of Pharmaceutical Care; Health

Information Systems; Drug Utilization

--- end of page=68 ---
## Página 70
**INTRODUÇÃO**

Os Estudos de Utilização de Medicamentos (EUM) são uma ferramenta importante

da farmacoepidemiologia que permitem o entendimento da interação entre os medicamentos e

a população . Tais estudos atendem a diferentes fins, como a descrição de padrões de uso de

medicamentos; identificação de variações no perfil terapêutico ao longo do tempo; avaliação

do efeito de medidas educativas, informativas e reguladoras; padrões de prescrição entre

outros . No âmbito da saúde pública, são fundamentais para o planejamento das ações em

saúde, permitindo determinar prioridades de ação e apoiar a tomada de decisão .

Embora o uso de dados primários seja uma estratégia utilizada para a realização dos

EUM, estes estudos demandam investimento, requerem tempo e costumam lidar com amostras

de populações específicas. Neste contexto, os dados secundários, têm sido cada vez mais

utilizados, demandando do pesquisador um olhar criterioso acerca da qualidade destes dados .

Adicionalmente, o paradigma das evidências de mundo real vem fortalecendo o interesse por

dados assistenciais no contexto da regulação e avaliação em saúde .

Ao analisar a disponibilidade de bancos de dados aplicáveis aos EUM, cerca de

125 possíveis fontes já foram identificadas na América Latina, sendo, entretanto, apenas 30%

publicamente acessíveis . No Brasil, estima-se que estão disponíveis mais de 54 Sistemas de

Informações em Saúde de abrangência nacional, sob a gestão do Departamento de Informática

do SUS (DATASUS) . Dentre estes, destaca-se o Sistema de Informações Ambulatoriais (SIA

SUS), cujos dados estão acessíveis publicamente e permitem o controle e o monitoramento da

produção ambulatorial da Atenção Primária e Especializada realizada pelos prestadores do

SUS, sendo o principal SIS utilizado para EUM no país . No âmbito da assistência

farmacêutica, destaca-se a disponibilidade de registros individualizados de tratamentos

disponibilizados por meio do Componente Especializado da Assistência Farmacêutica (CEAF)

os quais fazem parte dos procedimentos ambulatoriais fornecidos mediante o registro de

autorizações de procedimentos ambulatoriais (APAC) .

Os dados do SIA-SUS são disseminados publicamente pelo DATASUS de forma

fragmentada, em diferentes arquivos. Aqueles de maior interesse para a pesquisa

farmacoepidemiológica são: (i) o arquivo de produção ambulatorial (PA), que reúne as

informações de todos os procedimentos ambulatoriais realizados pelos estabelecimentos

brasileiros que prestam serviços ao SUS e, (ii) aquele que reúne apenas os procedimentos

ambulatoriais referentes aos medicamentos do CEAF (APAC-M). Uma limitação importante

--- end of page=69 ---
## Página 71
disso diz respeito à unidade de registros, a qual é comumente disseminada em arquivos focados

no número de procedimentos faturados e não de pacientes. Assim, a condução de EUM exige

uma série de transformações dos dados disseminados de modo a viabilizar os objetivos da

pesquisa .

Conforme o exposto, o uso do SIA-SUS como fonte de informações para EUM

requer uma etapa prévia de tratamento dos dados, uma vez que o uso dos arquivos na sua forma

bruta pode levar a resultados pouco representativos. Apesar disso, ainda são escassos os estudos

que buscam validar as transformações necessárias destes bancos, assim como delimitar suas

implicações e limitações para a adição em EUM. Desta forma, o objetivo deste estudo é analisar

a consistência entre os bancos de registro de procedimentos ambulatoriais (PA e APAC)

relacionados ao uso de medicamentos do CEAF e propor a construção de uma base de dados

relacional e unificada - _Base de dados para Estudos de Utilização de Medicamentos do SUS_

_(BEM-SUS)_ - a fim de qualificar as fontes de informação para EUM no país.

**MÉTODOS**

_Contexto_

As dispensações do CEAF requerem aprovação prévia do gestor estadual para

execução e, autorização do ente federal para ressarcimento dos recursos investidos na operação.

Assim, cada solicitação de medicamentos do CEAF que cumpra com os critérios clínicos

pertinentes, conforme Protocolos Clínicos e Diretrizes Terapêuticas (PCDT) da condição que

se pretende tratar, precisa ter sua dispensação aprovada pela Secretaria Estadual de Saúde (SES)

competente. Para fins de faturamento, é necessário que o órgão apresente ao Ministério da

Saúde (MS) uma solicitação de Autorização de Procedimento Ambulatorial (APAC). Cada

solicitação tem um código único e inclui: o código do estabelecimento responsável pela

dispensação, conforme o Cadastro Nacional de Estabelecimentos de Saúde (CNES), os dados

do usuário para o qual o procedimento se destina, e o código que identifica o procedimento

(medicamento), conforme a Tabela de Procedimentos, Medicamentos e OPM do SUS. Estas

solicitações de APAC são enviadas mensalmente pelos Estados e são processadas a nível

federal, retornando ao estado na forma de relatório, indicando se foram, ou não, autorizadas.

Tanto os dados referentes às solicitações quanto aqueles sobre a autorização das APACs

compõem o SIA-SUS. Em termos práticos, uma APAC autorizada significa que a União

autorizou o faturamento daquele procedimento e que o Estado poderá executá-lo. Por outro

lado, os custos de uma APAC não autorizada, se executada, recairão sobre os cofres da SES

--- end of page=70 ---
## Página 72
competente. Uma APAC compreende a dispensação de um medicamento para uma indicação,

por um período de até três meses a um usuário. Assim, a competência de uma APAC é de até 3

meses, ou até 3 dispensações, sendo mandatório que o Estado envie ao MS, a cada mês de

competência, a quantidade de unidades farmacológicas dispensadas ao usuário, podendo ajustar

esta quantidade para zero quando não houver a efetiva dispensação .

Embora seja intuitivo assumir que o arquivo APAC-M esteja contido no arquivo

PA, essa não é uma verdade. É preciso considerar que o SIA-SUS propõe-se ao registro e

acompanhamento das ações de saúde, bem como ao controle orçamentário e financeiro das

mesmas, exigindo que o sistema permita consultas tanto a nível dos usuários atendidos quanto

a nível de ações executadas e processos . O arquivo APAC-M, por exemplo, inclui o Cartão

Nacional de Saúde (CNS) do usuário de forma codificada (anonimizada), informação que

permite a realização de uma coorte a partir de dados secundários. Contudo, este mesmo arquivo

não inclui, necessariamente, o registro de todos os medicamentos que são dispensados a um

usuário. No arquivo PA não consta o CNS do usuário, o que diminui as oportunidades de análise

para EUM, porém inclui o registro de todos os medicamentos dispensados ao usuário . Soma

se o fato de que a base de dados utilizada possui caráter contábil, sendo focada no

processamento em relação ao medicamento e não no indivíduo. Desta forma, usuários em uso

contínuo de medicamentos podem ter inúmeras registros, dificultando a análise de suas

características individuais, assim como a identificação de sua trajetória no CEAF .

_Acesso aos dados_

A análise dos arquivos PA e APAC-M e posterior construção da BEM-SUS, foi

realizada em três etapas (Figura 1). A primeira etapa compreendeu o download de 5.991

arquivos de dados do SIA-SUS (3.342 referentes à PA, e 2.759 à APAC-M). Cada arquivo

representa a produção ambulatorial de um estado brasileiro em um determinado mês. O

download foi realizado diretamente do repositório de dados do DATASUS, a partir de conexão

FTP (ftp.datasus.gov.br), abrangendo todas as unidades federativas e os dados enviados pelas

Secretarias Estaduais ao Ministério da Saúde no período de janeiro de 2013 até junho de 2022.

Todos os arquivos foram acessados no formato DBC e somaram 2,9 terabytes de dados. Em

seguida, foram descompactados para o formato DBF a partir do uso do programa _Tabwin_

oferecido pelo próprio DATASUS.

A segunda etapa compreendeu a conversão dos arquivos DBF para o formato.SAV,

e sua posterior unificação, tendo como resultado dois arquivos independentes: PA e APAC-M.

--- end of page=71 ---
## Página 73
Para o arquivo PA foram considerados apenas os registros que se referiam aos procedimentos

relacionados aos medicamentos do CEAF (procedimentos que iniciam com a numeração

“ _0604_ ”, conforme a Tabela de Procedimentos, Medicamentos e OPM do SUS), através de filtro

aplicado à variável “PA_PROC_ID”. Em ambos os arquivos (PA e APAC-M) foram mantidos

apenas os registros cuja competência compreendia o período entre janeiro de 2013 e março de

2022 (filtros aplicados às variáveis PA_CMP e AP_CMP, respectivamente).

A terceira e última etapa, tratou-se da construção de um banco de dados relacional

(BEM-SUS). Para tanto, foram selecionadas apenas as variáveis de interesse para EUM de

ambos os arquivos (PA e APAC-M) (Quadro 1). Em seguida, foram excluídos os registros

duplicados do arquivo APAC-M; sendo considerados duplicados registros de dados iguais para

as variáveis: número de autorização da APAC (AP_AUTORIZ e PA_AUTORIZ), mês de

dispensação do medicamento (AP_CMP e PA_CMP) e mês de envio dos dados pela SES

(AP_MVM e PA_MVM). Por fim, a BEM-SUS foi construída a partir da inclusão do CNS do

usuário, disponível no arquivo APAC-M, no arquivo PA (Figura 1). A inclusão do CNS do

usuário foi realizada a partir de relacionamento determinístico de dados, tendo como variáveis

identificadoras de caso (chave primária) as mesmas que foram utilizadas para a exclusão de

duplicatas (15). Para cada codificação distinta do CNS obtido, considerou-se um usuário

distinto.

Para as análises, os medicamentos do CEAF foram classificados de acordo com o

segundo e terceiro nível da _Anatomical Therapeutic Chemical_ (ATC) da Organização Mundial

de Saúde, enquanto a condição que se pretende tratar, ou indicação de uso de cada

medicamento, foi categorizado segundo sua categoria pela 10a Revisão da Classificação

Estatística Internacional de Doenças e Problemas Relacionados à Saúde (CID-10) (16,17).

Foram consideradas como efetivamente dispensadas as competências de APAC com

quantidade produzida (PA_QTDPRO) superior a zero, e como faturadas as competências cuja

quantidade aprovada pelo MS (PA_QTDAPR) era superior a zero.

As etapas de transformação e análise foram conduzidas com apoio do programa

_Satistical Package for the Social Sciences_ (SPSS) versão 28.0® para Windows (SPSS Inc.,

Chicago, IL, EUA) (18).

**RESULTADOS**

_Análise dos arquivos PA e APAC-M_

--- end of page=72 ---
## Página 74
Os arquivos PA e APAC-M apresentam 239.125.819 e 180.692.466 registros,

respectivamente. Cada caso representa uma de até três competências de uma APAC. Em outras

palavras, pode-se dizer que um caso identifica um medicamento para uma indicação (CID-10),

a ser utilizado por um usuário em um determinado mês.

Ao analisar os diferentes arquivos (PA e APAC-M), observou-se que todos os

registros constantes no arquivo APAC-M também aparecem no arquivo PA. Contudo, o arquivo

APAC-M apresenta apenas 75,6% de todos os registros do arquivo PA. Foi observado menor

número de casos no arquivo APAC-M para todos os trimestres analisados (Figura 2A),

independentemente da faixa etária, região de residência ou sexo dos usuários ao qual se referia

aquela competência APAC. Quando considerados os registros que se referiam a usuários com

menos de um ano de idade identificou-se que apenas 20,6% daqueles que constavam no arquivo

PA também apareciam no arquivo APAC-M (Tabela 1).

O sub-registro observado no arquivo APAC-M, em relação ao arquivo PA, também

ocorreu de forma irrestrita à indicação ou categoria ATC do medicamento (Tabela 1). A

indicação (CID-10) com menor proporção de registros encontrados no arquivo APAC-M foi

“doenças do olho e anexos (46,9%), seguido de “doenças do aparelho geniturinário” (48,9%) e

“fatores que exercem influência sobre o estado de saúde e o contato com serviços de saúde”

(49,6%). Considerando o agrupamento da ATC, a maior proporção de sub-registro ocorreu para

“medicamentos para transtornos relacionados à acidez” (9,8% dos casos encontrados).

Ademais, há registros que aparecem apenas no arquivo PA: referentes aos medicamentos

imunoglobulina humana 3,0 gramas e octreotida 0,5mg/ml. Dos 344 diferentes medicamentos

ao qual se referem os registros do arquivo PA, 71 (20%) possuem menos da metade dos

registros relacionados no arquivo APAC-M.

_Análise da BEM-SUS_

Uma vez consolidados os arquivos PA e APAC-M, formou-se a BEM-SUS. A base

de dados unificada apresenta os mesmos 239.125.819 registros do arquivo PA, com a inclusão

da informação CNS codificado do usuário, proveniente do arquivo APAC-PA. O

relacionamento determinístico dos dados permitiu o vínculo de 99,96% dos registros,

remanescendo 97.828 registros (0,04%) para os quais a informação CNS está ausente. Desta

forma, a BEM-SUS apresenta 239.027.991 registros vinculados referentes a 6.431.208

diferentes usuários, além de 97.828 para os quais não há vínculo com usuário.

--- end of page=73 ---
## Página 75
Do total de registros da BEM-SUS, 84% representam casos que geraram a efetiva

dispensação do medicamento e 82% referem-se a competências com faturamento autorizado

pelo MS (Figura 2B). A diferença absoluta entre registros dispensados e faturados é de

42.201.364 (17,5%) casos durante o período analisado.

Segundo análise pela categoria de CID-10, os casos relacionados a “neoplasias” são

aqueles que mais apresentam competências que não geraram a efetiva dispensação do

medicamento (34%). Por outro lado, os códigos categorizados como “fatores que exercem

influência sobre o estado de saúde e o contato com serviços de saúde” e “algumas doenças

infecciosas e parasitárias” apresentaram dispensação efetiva em mais de 90% dos registros. Se

consideradas as subcategorias temos que os CID-10 B34, B22 e G51, G82 e G25 apresentaram

a maior proporção de registro com dispensação não efetivada (aproximadamente 45%),

enquanto os CID-10 G35, Z94, B18, G12 e E74 apresentaram mais de 90% dos registros com

alguma quantidade dispensada.

Para 35 medicamentos, mais da metade dos registros não apresentam quantidade

dispensada, enquanto para outros a quantidade dispensada foi igual a zero (Tabela 2). Ao

analisar pelo segundo nível da ATC, a proporção de registros que possuem maior número de

casos de dispensação efetivada foram para os “antivirais para uso sistêmico (92%). Outrossim,

96% dos registros dos “Medicamentos para transtornos relacionados à acidez” possuem

quantidade dispensada igual a zero.

**DISCUSSÃO**

Há um número crescente de publicações que utilizam os arquivos de produção

ambulatorial para inferir sobre a dispensação e uso de medicamentos no Brasil; porém carentes

de detalhamento metodológico quanto à seleção e tratamento dos dados analisados.

Conforme mostram os resultados, os arquivos PA e APAC-M apresentam

fragilidades com implicação direta aos resultados. Embora o uso dos arquivos APAC-M

permita análises que considerem os usuários como unidade de observação, estima-se que seu

uso sem a devida vinculação com os arquivos do banco PA acarretaria resultados subestimados

em aproximadamente 25%. No arquivo APAC-M não é possível verificar os registros que

houve a efetiva dispensação do medicamento; assim, a subestimação do número de usuários

atendidos tende a ser ainda maior. A consideração exclusiva dos dados dos arquivos PA, por

sua vez, além de não permitir análises a nível de usuário, pode levar a uma superestimação de

16% dos resultados, caso não sejam desconsiderados os registros em que não houve a

--- end of page=74 ---
## Página 76
dispensação efetiva do medicamento, ou de 18% caso o objeto de interesse se restrinja às

dispensações faturadas pelo Ministério da Saúde.

Para entender os motivos que levam à subestimação dos registros nos arquivos de

APAC-M é necessário conhecer o fluxo de execução do CEAF e a operacionalização da APAC

no SIA-SUS. Para que o usuário tenha acesso aos medicamentos é necessário que faça uma

solicitação à SES, a partir da entrega do Laudo de Solicitação de Medicamentos (LME),

acompanhado de documentos clínicos. Cada LME comporta o preenchimento de múltiplos

medicamentos, para apenas uma indicação (CID-10). É a partir das informações desta LME que

- estado alimenta o SIA-SUS. Por mais que sejam registrados dois medicamentos diferentes no

SIA-SUS, se forem destinados ao mesmo usuário para a mesma condição de saúde, a

informação disseminada pelo arquivo APAC-M contemplará apenas um destes medicamentos

(um registro por LME), acarretando na subestimação da informação. Essa alegação fica

evidenciada quando analisados os registros referentes às “doenças do olho e anexo”, que

incluem o glaucoma (apenas 46,9% dos registros constantes no arquivo PA aparecem no

arquivo APAC-M), já que o tratamento desta condição envolve a combinação de diferentes

medicamentos. Tal sistemática pode gerar inconsistências importantes, já que em um mês

poderá haver o medicamento A e no outro, o medicamento B, o que dificulta ainda mais a

execução de análises farmacoepidemiológicas a partir deste conjunto de dados.

A superestimação dos dados de utilização de medicamentos no arquivo PA refere

se à vigência de uma APAC. Quando o usuário possui solicitação aprovada pela SES, possui o

direito de retirar este medicamento por um determinado período, que pode ser de até 3 (nos

anos de 2013 – 2019), ou 6 meses (2019 -2022). Assim, são geradas 1 ou 2 APAC para cada

LME. Supondo que o período aprovado para dispensação seja de 3 meses, o estado deve enviar

as informações para o SIA-SUS nesses três períodos independentemente se houve a efetiva

dispensação. Nesse caso, no campo relacionado à quantidade dispensada do medicamento no

SIA-SUS será zero.

Ainda sobre o tempo de vigência, é importante considerar que o registro dos

procedimentos no SIA-SUS é realizado para todas APACs apresentadas pelas SES. Caso haja

a aprovação do pedido e geração da APAC e o usuário não faça a retirada do medicamento em

um determinado mês, o registro deste procedimento não é excluído, porém a quantidade

dispensada permanecerá igual a zero. Casos com esta característica representam dispensações

que não ocorreram, e que podem superestimar os resultados. Tal limitação pode ser contornada

--- end of page=75 ---
## Página 77
a partir da aplicação de filtros de análise, ou de seleção de casos específicos, motivo pelo qual

os arquivos PA são preferidos em relação ao APAC-M.

Apesar das fragilidades identificadas serem marcantes, em especial se considerado

- arquivo APAC-M, não foram encontrados outros estudos que tenham apresentado ou

discutido tais questões como potenciais limitações à análise destes dados. O que se observa nas

publicações realizadas a partir dos dados do SIA-SUS , sejam de EUM quanto para

estimativa do número de usuários ou de análise de impacto orçamentário para inclusão de

medicamentos no âmbito do SUS, é que muitas vezes não é informado qual foi o arquivo

considerado para a análise dos dados; e, quando informado que o arquivo utilizado foi o APAC

M, não há qualquer menção a limitações, provocando incerteza acerca da validade dos

resultados produzidos a partir destes conjuntos de dados até hoje.

Como forma de contornar as fragilidades reveladas propõe-se a construção de uma

base de dados relacional: BEM-SUS. Além de representar o total real de procedimentos

efetivamente executados pelo CEAF, permite a realização de análises de dados considerando

duas unidades de observação distintas: medicamentos e usuários. Explica-se: embora o arquivo

PA seja preferido para análises de medicamentos do CEAF, esse não traz informação acerca do

número do CNS de o usuário; já o arquivo APAC-M o traz, permitindo que sejam realizadas

análises tendo o usuário como unidade de observação. Assim, relacionando os dois arquivos

PA e APAC-M constrói-se um conjunto de dados pelo qual podem ser realizadas análises

farmacoepidemiológicas, incluindo coortes retrospectivas. Iniciativas de integração de bases de

dados do DATASUS já tem sido propostas, mas com escopos distintos, como o SISONCO e a

base nacional de dados de Terapia Renal Substitutiva .

Optou-se por manter os registros em que não foi efetivada a dispensação pois trata

se de uma métrica importante para análise retrospectiva de adesão do medicamento ao longo

do tempo. Da mesma forma, as variáveis relacionadas a quantidade do medicamento dispensada

e a aprovada pelo MS foram mantidas na base pois possuem propósitos distintos: enquanto a

quantidade produzida informada pelo estado constitui na efetiva dispensação do medicamento

ao usuário, sendo útil para EUM, a quantidade aprovada pode medir o gasto a ser financiado

pelo MS. A diferença no número de registros e de usuários ao considerar o total de registros em

comparação com os registros que possuem uma quantidade de medicamentos dispensada ou

aprovada é grande o suficiente para considerar a necessidade de tratamento dos dados para

EUM.

--- end of page=76 ---
## Página 78
O número de usuários identificados na BEM-SUS (6.431.208) é semelhante ao

encontrado em estudo que analisou os arquivos APAC-M entre 2008 e 2019 (6.505.722). Os

dados relacionados ao sexo e faixa etária também são semelhantes, o que corrobora a

consistência dos dados encontrados .

Ao proporcionar uma visão mais abrangente do perfil de utilização de

medicamentos, a BEM-SUS auxilia na identificação de utilização e adesão de medicamentos

de forma mais robusta e confiável. Dessa forma, a base possui o potencial de contribui

diretamente para a otimização dos recursos e a melhoria da qualidade da assistência

farmacêutica oferecida à população.

A construção de uma base de dados desta envergadura não é uma novidade, pois

outros autores já haviam identificado a carência de tal ferramenta e proposto sua construção .

Contudo, tal tarefa se constitui em um processo dinâmico, já que os dados utilizados são

provenientes de diferentes fontes/arquivos e seu registro e disseminação pode ser alterado ao

longo do tempo, seja por modificações à nível de gestão e execução do componente ou à nível

de gestão e estruturação dos próprios arquivos pelo Datasus, por exemplo. Soma-se a

fragilidade da documentação e registro, não apenas das alterações que ocorrem (por exemplo,

a mudança de competência de 3 para 6 meses por LME e a renovação automática do LME e de

processamento de APAC ocorrida durante a pandemia de COVID-19) . Portanto, o que se

apresenta neste artigo é uma proposta aprimorada do que já existia em literatura, já que se trata

de uma base de dados centrada nas pessoas – que tem o usuário de medicamentos como unidade

de observação principal – e que permite análises longitudinais, a exemplo da formação de

coortes específicas, impossíveis de serem realizadas a partir dos arquivos de dados originais.

Esta, contudo, não tem a pretensão de ser a versão final, admitindo que ainda possam existir

questões ainda não identificadas e discutidas pelos autores, e que poderão ser apresentadas por

outros pesquisadores que realizam EUM.

Uma das principais limitações deste estudo refere-se a possível duplicação de

usuários, visto que um paciente pode possuir mais de um CNS . Porém, em termos

práticos, estima-se que raramente haverá um mesmo usuário cadastrado na base que utilize o

mesmo medicamento para a mesma indicação e no mesmo mês.

**CONCLUSÕES**

A utilização dos arquivos de produção ambulatorial para EUM no âmbito do CEAF

deve considerar a necessidade prévia das devidas transformações e vinculações entre os bancos

--- end of page=77 ---
## Página 79
de dados disponíveis. Tais requisitos são consistentes com os aspectos operacionais desse

Componente. A não consideração destes passos confere implicações na interpretação dos dados.

Espera-se que os passos descritos para construção da BEM-SUS, bem como seus dados

consolidados, possam ser utilizados para contribuir em futuros EUM, análises de impacto

orçamentário de novas tecnologias e avaliação do uso racional de medicamentos, um dos pilares

da Política Nacional da Assistência Farmacêutica.

**CONTRIBUIÇÕES DOS AUTORES**

RES trabalhou na concepção, metodologia e resultados do artigo; ATF, nos resultados,

discussão e revisão final; IRZ, na discussão e revisão final e; SSM, na metodologia, resultados

e revisão final.
