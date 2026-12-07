# 0150_Cateter_esofágico_para_medição_de_temperatura_durante_procedimento_de_ablação_cardíaca_por_rádiofreq

## Página 1

**Brasília,** **Fevereiro** **de** **2009**

### **UNIVERSIDADE DE BRASÍLIA**

FACULDADE DE TECNOLOGIA

--- end of page=0 ---
## Página 2
--- end of page=1 ---
## Página 3
UNIVERSIDADE DE BRASILIA

Faculdade de Tecnologia

_Relatório_ _submetido_ _ao_ _Departamento_ _de_ _Engenharia_

_Elétrica_ _como_ _requisito_ _parcial_ _para_ _obtenção_

_do_ _grau_ _de_ _Mestre_ _em_ _Engenharia_ _Elétrica_

Banca Examinadora

Prof. Ícaro dos Santos, Ph.D. (ENE/UnB)

_Orientador_

Prof. Leonardo R. A. X. Menezes, Doutor

(ENE/UnB)
_Examinador_ _interno_

Profa. Fátima Mrue, Doutora (FM/UFG)

_Examinadora_ _externa_

--- end of page=2 ---
## Página 4
--- end of page=3 ---
## Página 5
**Dedicatórias**

_Dedico este trabalho a Deus, que até aqui tem_

_me_ _ajudado,_ _liberando_ _porção_ _de_ _Sua_ _sabedo-_

_ria_ _que_ _é_ _infinita_ _e_ _tem_ _colocado_ _as_ _pessoas_

_certas_ _nos_ _lugares_ _certos_ _ao_ _tempo_ _certo_ .

--- end of page=4 ---
## Página 6
--- end of page=5 ---
## Página 7
**Agradecimentos**

_Agradeço_ _à_ _minha_ _família,_ _principalmente_ _à_ _minha_ _esposa_ _Cleide_ _Neia_ _que_ _sempre_ _esteve_

_ao_ _meu_ _lado,_ _oferecendo-me_ _suporte._ _A_ _meu_ _irmão_ _Hugo_ _pelas_ _contribuições._ _A_ _minha_

_cunhada_ _Aline_ _pela_ _revisão._ _Ao_ _meu_ _orientador_ _Ícaro_ _que_ _me_ _fez_ _entender_ _que_ _as_ _coisas_

_conseguidas_ _com_ _esforço_ _e_ _luta_ _são_ _mais_ _proveitosas,_ _ensinando-me_ _a_ _confiar_ _em_ _suas_

_direções._ _Aos_ _demais_ _professores_ _que_ _participaram_ _deste_ _trabalho_ _e_ _aos_ _técnicos_ _da_ _UNB_

_pela_ _ajuda_ _despendida._ _Em_ _especial_ _ao_ _Eng._ _Civil_ _Leonardo_ _Ryozo_ _Katori_ _que_ _foi_ _o_

_primeiro_ _a_ _plantar_ _a_ _semente_ _no_ _solo_ _fértil_ _dos_ _estudos_ _na_ _minha_ _vida,_ _investindo_ _em_

_mim_ _e_ _tornando-se_ _um_ _grande_ _referencial_ _em_ _minha_ _vida._

--- end of page=6 ---
## Página 8
**RESUMO**

O trabalho visou abordar - problema de fístula atrio-esôfagica durante - procedimento de ablação

por RF. Através de um modelo computacional em elementos finitos obtemos dados sobre - com
portamento da temperatura ao longo da região entre átrio e esôfago e sua propagação durante

- procedimento de ablação. Estes dados nos permitiram projetar - cateter esôfagico - que foi
desenvolvido, este cateter tinha uma acurácia de 0,05 _[◦]_ C com P _<_ 0 _,_ 05 (ANOVA) variando de 25

_◦_ C a 75 _◦_ C. A busca por resultados mais acurados e precisos nos levou a desenvolver como com
plemento um equipamento para mensurar - tempo de relaxamento em tecidos. O equipamento

desenvolvido obteve os seguintes resultados para agar gel: tempo de relaxamento de 4,69 segundos
e difusitividade térmica de 1 _,_ 3679 _e−_ 7 _±_ 2,76e-9 _m_ _/s_, resultado 6 % divergente do cálculo teórico
of 1,4559e-7 _m_ _/s_ .

**ABSTRACT**

The atrial-esophageal fistula is a potentially fatal complication of radiofrequency cardiac ablation.

We developed a finite element model in order to determine the behavior of temperature along the

region between the atrium and esophagus during the ablation procedure. The results of the model

were used in order to design, build and test an esophageal catheter. The catheter accuracy was 0,05

_◦_ C in the 25 _◦_ C - 75 _◦_ C range (p<0,05). In addition, we developed an instrument to measure the

thermal relaxation time of agar a commonly used substance for the study of ablation procedures.

The results showed that its thermal relaxation time and thermal diffusivity was of 4,69 seconds
and 1 _,_ 3679 _e−_ 7 _±_ 2 _,_ 76 _e−_ 9 _m_ _/s_ respectively.

--- end of page=7 ---
## Página 9
# **SUMÁRIO**

**1** **Introdução . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .** **1**

1.1 Contextualização ..................................................................... 1

1.1.1 Anatomia do coração - O complexo estimulante do coração .......... 2

1.1.2 O esôfago e - átrio esquerdo ..................................................... 3

1.2 Definição do problema .............................................................. 4

1.3 Objetivos do projeto................................................................. 4

1.4 Apresentação da dissertação ...................................................... 5

**2** **Revisão** **Bibliográfica . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .** **7**

2.1 Introdução .............................................................................. 7

2.2 Ablação................................................................................... 7

2.2.1 Indicações da ablação ............................................................... 8

2.3 Ablação Cardíaca ..................................................................... 8

2.4 Fístula átrio-esofágica.............................................................. 10

**3** **Simulação** **de** **ablação** **átrio-esofágica** **com** **FEM. . . . . . . . . . . . . . . . . . . . .** **11**

3.1 Introdução .............................................................................. 11

3.2 Metodologia ............................................................................ 11

3.2.1 O cateter ................................................................................ 13

3.2.2 A modelagem das estruturas da equação de biotransferência de

calor ...................................................................................... 15

3.2.3 Resultados ............................................................................... 16

**4** **Cateter** **esofágico . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .** **21**

4.1 Introdução .............................................................................. 21

4.2 O Cateter................................................................................ 21

4.3 A aquisição de dados ................................................................. 23

4.4 Interface gráfica ..................................................................... 23

4.5 Calibração e resultados ............................................................ 24

**5** **Evidência** **experimental** **de** **condução** **hiperbólica** **de** **calor** **em** **agar** **27**

5.1 Introdução .............................................................................. 27

5.2 Modelagem e Metodologia......................................................... 27

5.3 Modelo experimental ................................................................ 31

5.3.1 Aquisição e processamento dos dados .......................................... 33

iii

--- end of page=8 ---
## Página 10
5.4 Resultados ............................................................................... 34

**6** **Conclusões . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .** **37**

**REFERÊNCIAS** **BIBLIOGRÁFICAS . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .** **39**

--- end of page=9 ---
## Página 11
# **LISTA DE FIGURAS**

1.1 Anatomia do coração.(Com adaptações) ....................................................... 2

1.2 Complexo estimulante do coração.(Com adaptações) ....................................... 3

1.3 Vista Lateral do coração.(Com adaptações) ................................................... 4

1.4 Corte transversal T8-T9.(Com adaptações) ................................................... 5

3.1 Esquema em 2D da geometria do modelo.(mm) ................................................. 12

3.2 Variação do _σ_ x temperatura. ........................................................................ 14

3.3 Condições de contorno para condutividade média DC. ........................................ 15

3.4 Condições de contorno para equação de biotransferência de calor. ......................... 16

3.5 Resultado de ablação por RF após 900 segundos................................................ 17

3.6 Variação da temperatura em 900 segundos........................................................ 18

3.7 Variação da tensão elétrica em 900 segundos. .................................................... 18

3.8 Localização dos termistores no modelo............................................................. 19

3.9 Temperatura termistores x tempo. .................................................................. 19

4.1 Cateter esofágico. ........................................................................................ 22

4.2 Cateter esofágico desenvolvido. ...................................................................... 22

4.3 Placa de acondicionamento e amplificação de sinais. ........................................... 23

4.4 Interface gráfica projetada............................................................................. 24

4.5 Curva de calibração típica. ............................................................................ 25

5.1 Esquema do equipamento desenvolvido. ........................................................... 31

5.2 Detalhe do posicionamento dos termopares. ...................................................... 32

5.3 Curva original e sua curva ajustada por processo de fitting. ................................. 33

5.4 Mensuração das distâncias entre termopares na amostra de gel agar-agar................ 34

v

--- end of page=10 ---
## Página 12
--- end of page=11 ---
## Página 13
# **LISTA DE TABELAS**

2.1 Número de complicações nos 755 pacientes do registro. ....................................... 9

3.1 Parâmetros das estruturas no subdomínio da equação de condutividade média DC. .. 13

3.2 Parâmetros de contorno para condutividade média DC. ...................................... 14

3.3 Parâmetros das estruturas no subdomínio da equação de biotransferência de calor. ... 15

3.4 Parâmetros de contorno da equação de biotransferência de calor. .......................... 16

3.5 Valores de temperatura ao longo do esôfago e átrio após 900 segundos. .................. 19

4.1 Cores x temperatura no átrio e esôfago de 0 à 300 segundos. ................................ 25

5.1 Valores para função de ajuste de soma de senos. ................................................ 34

vii

--- end of page=12 ---
## Página 14
--- end of page=13 ---
## Página 15
# **LISTA DE SÍMBOLOS**

**Símbolos** **Latinos**

_A_ Área [m ]

_Cp_ Calor especifico a pressão constante [kJ/kg.K]

_T_ Temperatura [K]
_h_ Coeficiente de transferência de calor [W/m _·_ K]
_Q,_ ̇ _q_ ̇ Taxa de transferência de calor, taxa de transferência de calor [W,W/kg]

por unidade de massa

_q_ ̇

_′′_
Fluxo de calor por unidade de área [ _J/m_ ou

_W/m_ ]
_J_ Densidade de corrente [ _A/m_ ]

_E_ Intensidade do campo elétrico [ _V/m_ ]
_Qm_ Energia gerada por processos metabólicos [ _W/m_ ]
_Qe_ Fonte de energia espacial [ _W/m_ ]

_Tb_ Temperatura do sangue [K]
_Cpb_ Calor especifico do sangue [kJ/kg _·_ K]

_wb_ perfusão do sangue [1/s]
_Qj_ Fonte de corrente [ _A/m_ ]

_d_ Espessura [m]

**Símbolos** **Gregos**

_α_ Difusividade térmica [m /s]
Δ= _∇_ Laplaciano [ _∂x_ _[∂]_ _[,]_ _∂y_ _[∂]_ _[,]_ _∂z_ _[∂]_ []]

_ρ_ Densidade [kg/m ]

_κ_ Constante
_λ_ Condutividade térmica [W/m _·_ K]

_τ_ Tempo de relaxamento [s]
_ρb_ Densidade do sangue [kg/m ]

_σ_ Condutividade elétrica [S/m]
_∇_ Gradiente [ _∂x_ _[∂]_ _[,]_ _∂y_ _[∂]_ _[,]_ _∂z_ _[∂]_ []]

_η_ Coordenada perpendicular à superfície [x,y,z]

_ω_ Frequência [Hz]

ix

_∂x_ _[∂]_ _[,]_ _∂y_ _[∂]_

_∂y_ _[∂]_ _[,]_ _∂z_ _[∂]_

_∂z_ []]

_[∂]_ _[∂]_

_∂x_ _[,]_

_[∂]_ _[∂]_

_∂y_ _[,]_

_∂z_ []]

--- end of page=14 ---
## Página 16
**Siglas**

ABNT Associação Brasileira de Normas Técnicas

FEM _Finite_ _Element_ _Method_

RF Rádiofrequência

--- end of page=15 ---
## Página 17
## **Capítulo 1**

# **Introdução**

### **1.1 Contextualização**

Os últimos quinze anos têm sido - cenário de procedimentos cirúrgicos pouco invasivos, como
a Laparoscopia e a Videolaparoscopia , que têm a vantagem de não realizar grandes incisões, as

quais fragilizam - estado do paciente e aumentam - tempo necessário para sua recuperação, além

de exporem-no a infecções.

Neste contexto, a ablação se insere como uma alternativa pouco invasiva visando - tratamento

de taquicardia nodal atrio-ventricular, fibrilação atrial, palpitação atrial e taquicardia atrial, sendo

utilizada há mais de dez anos[1].

A ablação cardíaca com cateter em rádiofrequência é realizada por meio da introdução de um
cateter através da veia (acesso comum) ou artéria femural na perna[2, 3], utilizando a técnica de
Seldinger modificada para punção venosa[4], subindo até - coração, chegando ao átrio direito e

posteriormente ao átrio esquerdo. Guiado por meio de um fio guia e utilizando um aparelho de

raios "x", - médico posiciona corretamente - cateter na região com arritmia ou taquicardia. O

cateter é então ligado e gera calor através de ondas de RF (rádiofrequência), a região em foco é
aquecida por efeito _Joule_ , em sua maioria por condução e menos por radiação, a temperaturas
superiores a 50 _[◦]_ C, causando dano permanente aos tecidos atingidos e cessando a arritmia ou

taquicardia[5].

1Procedimento cirúrgico minimamente invasivo realizado sob efeito de anestesia, utilizada para diagnosticar

alterações na superfície dos órgãos ginecológicos

2Técnica cirúrgica minimamente invasiva realizada por auxílio de uma endocâmera (vídeo) no abdomen (laparo).

Para criar - espaço necessário as manobras cirúrgicas e adequada visualização das visceras abdominais a cavidade

peritonial é insuflada com gás carbônico.

3RFCA - Rádio Frequency Catheter Ablation
4Vaso de transporte do sangue venoso de grande calibre, rico em gás carbônico- _CO_ 2
5Vaso de transporte do sangue arterial de grande calibre, rico em oxigênio- _O_ 2
6Técnica que permite a inserção de cateteres em veias e artérias, num ângulo de 45 _◦_ em relação ao mesmo sentido

do fluxo sangüíneo.

7Lei de Joule é uma lei física que expressa a relação entre - calor gerado e a corrente elétrica que percorre um

condutor em determinado tempo.

--- end of page=16 ---
## Página 18
**1.1.1** **Anatomia** **do** **coração** **-** **O** **complexo** **estimulante** **do** **coração**

O átrio e o ventrículo trabalham juntos como uma bomba de cada lado do coração e o resultado

dos seus movimentos faz parte da sequência comum de eventos no ciclo cardíaco. O complexo
estimulante sino-atrial do coração consiste em células musculares cardíacas e fibras de condução

altamente especializadas para os impulsos iniciais e conduzindo-os rapidamente através do coração.

O tecido nodal inicia o batimento cardíaco e coordena as contrações das quatro câmaras do coração,

Figura 1.1[6].

Figura 1.1: Anatomia do coração.(Com adaptações)

O nó sinovial está localizado ântero-lateralmente logo abaixo do epicárdio na junção da

veia cava superior e do átrio direito, próximo da extremidade superior do sulco terminal. O nó
sinoatrial é o **marcapasso** **natural** **do** **coração**, Figura 1.2[7]. O nó sinoatrial inicia e regula os

impulsos para contratação, emitindo um impulso aproximadamente 70 vezes por minuto na maioria

das pessoas. O sinal de contração proveniente do nó sinoatrial espalha-se através da musculatura

de ambos os átrios. O nó sinoatrial é suprido por ambas as divisões da parte autônoma do sistema

nervoso através do plexo (nervo) cardíaco.

O nó atrioventricular é uma coleção menor de tecido nodal localizada na região póstero-inferior
do septo interatrial próximo do óstio do seio coronário. O sinal gerado pelo nó sinoatrial

passa através das paredes do átrio direito, propagado pelo músculo cardíaco, que transmite - sinal

rapidamente do nó sinoatrial para o nó atrioventricular. O nó atrioventricular então distribui o sinal
para os ventrículos através do fascículo atrioventricular. O fascículo atrioventricular passa do nó

8Que coordena - ciclo cardíaco.
9Nó sinusal, Nó sinoatrial ou Nódulo de Keith e Flack
10Parte anterior e lateral.
11Membrana que reveste a superfície externa do músculo cardíaco.
12Pequena coleção de tecido nodal, fibras musculares cardíacas especializadas e tecido conectivo fibroelástico

associado

13Designação genérica de formação divisória de órgãos ou de cavidades.
14Designação genérica de abertura que dá acesso a órgão tubular, ou está situado entre duas cavidades corporais

distintas.

15Termo genérico que designa pequeno feixe de fibras.

--- end of page=17 ---
## Página 19
Figura 1.2: Complexo estimulante do coração.(Com adaptações)

atrioventricular através do esqueleto fibroso isolante do coração e ao longo da parte membranácea
do septo interventricular. Na junção das partes membranáceas e muscular do septo, divide-se

em ramos direito e esquerdo, estes prosseguem de cada lado do septo interventricular muscular,

profundos ao endocárdio, e depois ramificam-se em ramos subendocárdicos (fibras de Purkinje),

que se estendem nas paredes dos respectivos ventrículos.

**1.1.2** **O** **esôfago** **e** **o** **átrio** **esquerdo**

O esôfago é um tubo fibromuscular que se estende da faringe até o estômago. Ele normalmente
é achatado ântero-posteriormente . Ele entra no mediastino superior entre a traquéia e a

coluna vertebral, onde se situa anterior aos corpos das vértebras T1 à T4. Inicialmente, inclina-se

para a esquerda mas é movido pelo arco da aorta para - plano mediano oposto à raiz do pulmão

esquerdo. No mediastino superior, normalmente - esôfago localiza-se no profundo (medial) ao

arco da aorta. O esôfago desce no mediastino posterior a partir do mediastino superior, passando
posterior e à direita do arco da aorta e posterior ao pericárdio e ao átrio esquerdo. Neste ponto

temos a menor distância entre - átrio esquerdo e - esôfago, pois - átrio esquerdo, - esôfago e

a aorta estão alinhados, com a aorta pressionando - esôfago contra a parede do átrio esquerdo.

Inferior ao arco, - esôfago novamente inclina-se para a esquerda à medida que se aproxima e passa
através do **hiato** **esofágico** , situado no diafragma no nível da vértebra T10, anterior à aorta.

O esôfago constitui - relacionamento posterior primário da base do coração, conforme ilustra a

Figura 1.3[8].

16Designação genérica de formação divisória de orgãos ou de cavidades
17Que vai ou que está de diante para trás.
18Espaço, no tórax, compreendido entre - esterno, por diante, a coluna vertebral, por trás, a base do pescoço, por

cima, - músculo diafragma, por baixo, e, de cada lado, uma das regiões pleuropulmonares, e no qual estão incluídos

órgãos diversos.

19Tubo cartilaginoso e membranoso que se segue à laringe e que, ao seu término, se bifurca, originando os dois

brônquios principais, direito e esquerdo; traquéia-artéria.

20Saco externamente fibroso e internamente seroso, que reveste por fora - coração.
21Abertura existente no diafragma, e que permite a continuidade das porções torácica e abdominal do esôfago.

--- end of page=18 ---
## Página 20
Figura 1.3: Vista Lateral do coração.(Com adaptações)

### **1.2 Definição do problema**

O procedimento cirúrgico para taquicardia cardíaca por ablação com RF tem muitas vantagens

assim como complicações. Cerca de 2 pacientes de 3960 submetidos ao procedimento no Brasil

até 2005, sofreram um tipo de dano chamado de injúria esofágica[1]. A injuria esofágica trata-se

da união por necrose dos tecidos entre - átrio esquerdo do coração e - esôfago, Figura 1.4[8],

sendo de difícil diagnóstico e causando a morte do paciente por hemorragia interna, uma vez que

- sangue é desviado diretamente para - estômago não sendo percebido pelo médico ou paciente.

Este fenômeno tem sido objeto de estudo de vários autores[1, 5, 9, 10, 11, 12] quanto ao uso do

procedimento de ablação com posições positivas e negativas.

Pela localização das estruturas do átrio e esôfago não há possibilidade de monitoramento de

temperatura na região entre o átrio e esôfago, havendo a necessidade de utilizar um cateter esofágico

para monitorar a temperatura no esôfago, complementando - monitoramento da temperatura do

cateter de ablação.

### **1.3 Objetivos do projeto**

O projeto teve como objetivo geral elaborar um cateter que introduzido no esôfago durante

- procedimento de ablação por RF, monitoraria a temperatura dentro do esôfago, evitando que
a mesma chegasse a 50 _[◦]_ C entre - esôfago e - átrio, permitindo ao médico - correto ajuste da

potência e do tempo da RF durante - procedimento.

O projeto teve como objetivos específicos:

_•_ Criar um sistema utilizando elementos finitos para simular o procedimento de ablação e gerar

resultados teóricos do comportamento da temperatura no esôfago ao longo do procedimento.

--- end of page=19 ---
## Página 21
Figura 1.4: Corte transversal T8-T9.(Com adaptações)

_•_ Projetar um cateter que através de um computador mostrará a temperatura de 5 termistores

em tempo real.

_•_ Projetar, testar e analisar os circuitos necessários a amplificar e amostrar os sinais obti
dos pelos termistores do cateter esofágico, avaliando seu desempenho como instrumento de

medição.

_•_ Realizar medições com - equipamento completo em ambiente simulado.

_•_ Comparar os resultados simulados com os experimentais e verificar a eficácia do equipamento

desenvolvido.

_•_ Desenvolver um artefato visando obter - tempo de relaxamento em tecidos, permitindo me
lhorar a acurácia e eficiência em elementos finitos com tecidos e processos biológicos.

### **1.4 Apresentação da dissertação**

No capítulo 2 é feita uma revisão bibliográfica sobre os problemas apontados por ablação

cardíaca. Em seguida, os resultados experimentais obtidos no software de elementos finitos são

discutidos no capítulo 3. O capítulo 4 descreve a metodologia empregada no desenvolvimento do

--- end of page=20 ---
## Página 22
cateter e seus resultados. Apresentamos os resultados experimentais de condutividade térmica em

gel agar-agar no capitulo 5, seguido das conclusões no capítulo 6.

--- end of page=21 ---
## Página 23
## **Capítulo 2**

# **Revisão Bibliográfica**

### **2.1 Introdução**

O esôfago relaciona-se anatomicamente com - átrio esquerdo (AE) e a face posterior do ven
trículo esquerdo. A menor distância existente entre a parede posterior do AE e - esôfago situa-se

na porção média do AE[13], na altura das vértebras T8-T9.

### **2.2 Ablação**

O estudo de ablação na medicina com os primeiros testes em animais teve início na década de 90.

Um dos primeiros estudos sobre o assunto tratava sobre as implicações do procedimento de ablação,

usando cobaias para verificar seus efeitos[5], sua contribuição foi evidenciar que temperaturas
superiores a 50 _[◦]_ C causam danos irreversíveis nos tecidos atingidos.

Ablação é a destruição de tecido patológico por meios térmicos; para isso, são empregados

princípios físicos com intuito de aquecer ou resfriar - tecido, com rádio frequência (RF), corrente
elétrica, micro-ondas, laser, ultra-som e resfriamento criogênico .

As aplicações clínicas por métodos ablativos incluem tratamento de câncer (pulmão, fígado,
cérebro, rim, próstata), hemorragia uterina, veias varicosas , hiperplasia prostática benigna e

arritmia cardíaca .

Atualmente a ablação por RF é um método muito utilizado[1]. O aquecimento gerado pelo
cateter atinge temperaturas entre 60 a 90 _[◦]_ C nos tecidos, com duração da aplicação variando

de 15 a 60 segundos, energia (potência) máxima liberada entre 20 e 60 Watts e frequência de

operação entre 460 e 550 kHz, promovendo morte celular devido a mudanças no pH sanguíneo,

1A criogenia é um ramo da físico-química que estuda tecnologias para a produção de temperaturas muito baixas
(abaixo de -150 _[◦]_ C, de -238 _[◦]_ F ou de 123 K), e - comportamento dos elementos e materiais nessas temperaturas

sendo que a tecnologia usada explora os efeitos de transferência térmica entre um agente e - meio. É associado com

a criobiologia, que é - estudo de baixas temperaturas em organismos.[http://pt.wikipedia.org/wiki/Criogenia].

2Relativo a varizes
3Aumento do desenvolvimento.
4Relativo a próstata.

--- end of page=22 ---
## Página 24
na atividade metabólica e permeabilidade vascular . Dependendo do tempo de exposição na

faixa de aquecimento acima mencionada, pode-se observar coagulação de proteínas, vaporização

de tecidos e carbonização dos mesmos[14, 16].

**2.2.1** **Indicações** **da** **ablação**

A ablação por suas características, tem sua aplicação recomendada em:

_•_ Palpitação taquicárdica, inclusive em crianças[17, 18, 19].

_•_ Palpitação taquicárdica após a ablação por RF de taquicardia supraventricular[20, 21].

_•_ Condução anterógrada de via anômala manifesta[17, 22].

_•_ Vulnerabilidade atrial[23].

_•_ Bradiarritmias .

Nestas doenças e demais arrtimias a possibilidade de sucesso no tratamento com - uso de

ablação tem mostrado-se eficaz[1].

### **2.3 Ablação Cardíaca**

A ablação por cateter, utilizando RF como fonte de energia, transformou-se no procedimento

eletivo para - tratamento de arritmias cardíacas (taquicardia regular por mecanismo discreto e
fibrilação atrial) e algumas formas de taquicardia paroxística supraventricular, em particular as

que resultam da presença de via anômala e as por re-entrada nodal[26, 27, 28, 29].

Entretanto, apesar do elevado índice de sucesso, alguns pacientes permanecem com queixas

de palpitação após procedimentos considerados eficazes. Tal fato tem sido observado por alguns

investigadores[30, 31] e sua ocorrência pode ser - resultado de vários tipos de transtornos do

ritmo, incluindo recorrência da taquicardia que motivou a ablação e - surgimento de novas formas

de arritmia. Em alguns casos, arritmias pré-existentes, supostamente assintomáticas, associadas

àquelas responsáveis pela indicação da ablação, podem ressurgir sintomáticas[21].

Existem complicações relacionadas às técnicas atualmente disponíveis para o tratamento cirúr
gico da fibrilação atrial (FA). Entre essas, merecem destaque: a fístula átrio-esofágica e a lesão

de artérias coronárias. A fístula átrio-esofágica ocorre devido à perfuração do fundo do átrio es
querdo, local com proximidade com a parede anterior do esôfago. Esta intercorrência, embora rara,

foi descrita por alguns autores[32, 33]. Mohr em estudo com 234 pacientes submetidos à ablação

da FA por RF e operações associadas, relataram a ocorrência desta complicação em 3 (1,3 %)
pacientes, necessitando de correção cirúrgica[32]. Em 1 dos pacientes ocorreu embolização de ar

5Bradiarritmia - Arritmias com Baixa Frequência Cardíaca (<60 bpm), Sustentada ou Temporária
6De inicio e final brusco
7Embolia - Afecção em que um vaso sangüíneo é obstruído por um coágulo de sangue, bolhas de ar, conglomerados

de bactérias ou gotículas de gordura.

--- end of page=23 ---
## Página 25
Tabela 2.1: Número de complicações nos 755 pacientes do registro.

|Tipo de complicação|Número de complicações|Porcentagem (%)|
|Fístula átrio-esofágica|1|0,1|
|Lesão do nervo frênico|2|0,2|
|Estenose/oclusão das veias pulmonares|3|0,4|
|Acidentes anestésicos|3|0,4|
|Derrame pericárdico|7|0,9|
|Acidente vascular encefálico|8|1,0|
|Ataque isquêmico transitório|11|1,4|
|Hematomas ou hemorragias|18|2,3|
|Tamponamento cardíaco|29|3,8|
|Taquicardia atrial pós-ablação|29|3,8|
|Total|111|14,3|

na circulação sangüínea, causando a ocorrência de acidente vascular cerebral isquêmico , decor
rente de embolia aérea, - que motivou - óbito deste paciente. Gillinov descreveu lesão esofágica

durante ablação cirúrgica por RF no fundo do átrio esquerdo, - que também ocasionou a morte

do paciente[34].

Doll buscou, identificar os possíveis fatores de riscos pré-operatórios, intra-operatórios e pós
operatórios para fístula átrio-esofágica. Infelizmente, os autores não conseguiram atingir seu ob
jetivo, no entanto, recomendam especial atenção aos pacientes que apresentam súbita alteração

neurológica pós-operatória, devido a íntima relação entre fístula átrio-esofágica e alteração no

sistema nervoso autônomo[35].

Fenelon realizou, buscando delinear - perfil da ablação curativa de fibrilação atrial no Brasil,

enviaram um formulário aos sócios da Sociedade Brasileira de Arritmias Cardíacas, inquirindo sobre

os dados de pacientes submetidos a ablação de FA entre setembro de 2005 e novembro de 2006.

No período do registro foram realizadas 755 cirúrgicas de ablação, havendo 35 % dos pacientes

necessitado de dois ou mais procedimentos. Houveram ainda 111 complicações (14,7 %) e 2 óbitos

(0,26 %). Os autores apresentaram quadro com os números de complicações no período de 2005 a
2006[36], conforme apresentado Tabela 2.1 .

Existem manobras cirúrgicas que podem ser realizadas para reduzir - risco desta complicação,

tais como a colocação de compressas no saco pericárdico posterior, para promover isolamento

entre - esôfago e - fundo do átrio esquerdo nos procedimentos invasivos. Nos casos em que
ecocardiograma transesofágico estiver sendo utilizado, deve-se tracionar cranialmente o transdutor

do ecocardiograma durante a ablação no fundo do átrio esquerdo[37].

8Isquemia - diminuição de suprimento arterial a um órgão ou região a níveis condicionantes de lesão tecidular

ainda reversível.

9Fonte. Fenelon et al. Ablação da fibrilação atrial no Brasil: resultados do registro da Sociedade Brasileira de

Arritmias Cardíacas

--- end of page=24 ---
## Página 26
### **2.4 Fístula átrio-esofágica**

A fístula átrio-esofágica é uma morbidade de difícil diagnóstico e controle. A maioria das lesões
são iatrogênicas e a crescente utilização de procedimentos endoscópios pode conduzir a uma maior

incidência de fístula átrio-esofágica nos próximos anos. O diagnóstico preciso e o tratamento eficaz

dependem do reconhecimento precoce dos aspectos clínicos e minuciosa interpretação das imagens.

O resultado é determinado pela origem e localização da lesão, presença concomitante de patologia

esofágica, tempo entre - aparecimento da fístula e - início do tratamento.

Quando a fístula átrio-esofágica ocorre, sua mortalidade pode chegar a 20 % e a demora no

tratamento de mais de 24 horas após a lesão pode duplicar o risco de morte. A reparação cirúrgica

é a melhor opção de tratamento para - manejo da fístula átrio-esofágica, uma vez que reduz a

mortalidade entre 50 % a 70 % quando comparada a outras intervenções terapêuticas[38].

Como prevenção a ocorrência de fístula, - uso de termômetro, corretamente calibrado, correla
cionando a temperatura entre - esôfago e - átrio esquerdo, tem sido uma alternativa viável e bem

empregada[1].

10Iatrogenia - refere-se a um estado de doença, efeitos adversos ou complicações causadas por ou resultantes do

tratamento médico.[http://pt.wikipedia.org/wiki/Iatrogenia]

--- end of page=25 ---
## Página 27
## **Capítulo 3**

# **Simulação de ablação átrio-esofágica** **com FEM**

### **3.1 Introdução**

Modelos computacionais que simulam a aplicação de ablação por RF, tem permitido prever

os efeitos e programar os parâmetros ajustáveis dos equipamentos. O presente capítulo têm por

interesse simular a aplicação de ablação por RF no átrio esquerdo na altura da vértebra T8-T9,

onde há um estreitamento entre o átrio esquerdo e o esôfago. A pouca separação entre as estruturas

tem sido objeto de estudos devido a um efeito colateral geralmente fatal chamado fístula esofágica.
A fístula ocorre quando há necrose do tecido devido a temperaturas acima de 50 _[◦]_ C(323,15 K) na

parede do átrio esquerdo chegando ao esôfago, criando-se uma comunicação direta entre - coração

e - esôfago. Com isto, - sangue é desviado para - estômago e a pessoa chega a óbito em poucas

horas após - procedimento.

Este capítulo apresentará um modelo em elementos finitos (FEM) que representará - proced
imento de ablação por RF no átrio esquerdo com - esôfago. O objetivo é analisar a distribuição

das temperaturas dentro do esôfago, de acordo com as distâncias dos termistores apresentadas

pelo cateter desenvolvido no capítulo 4. Permitindo correlacionar - efeito de transmissão de calor

através das estruturas, principalmente onde não é possível obter a temperatura, ou seja na região

entre - átrio e esôfago.

### **3.2 Metodologia**

O modelo proposto é composto por 6 elementos: cateter, eletrodo, parede do átrio, gordura,

parede do esôfago e saliva. Para a construção deste modelo foi utilizado como referência - modelo

proposto por Berjano[11]. Berjano com propriedade abordou - tema de simulação de ablação

abordando-o de forma prática, usando a equação de Pennes[39]. Ele aplicou e simulou os efeitos

do calor no esôfago, evitando assim complicações advindas de excesso de temperaturas nestas

estruturas, permitindo uma abordagem pré-cirúrgica de ajuste dos parâmetros dos equipamentos

--- end of page=26 ---
## Página 28
e seus efeitos nestas estruturas.

As dimensões (mm) e as partes adotadas no modelo teórico são mostradas na Figura 3.1.

Figura 3.1: Esquema em 2D da geometria do modelo.(mm)

O modelo foi construído em 2 dimensões (2D) com _software_ de elementos finitos, utilizando

dois sistemas de equações:

A equação de biotransferência de calor (3.1) que é uma aproximação da equação de calor em

tecidos definida por Pennes[39], que representa - metabolismo e a perfusão do sangue por uma

fonte de calor.

_ρCp_ _[∂T]_ [+] _[⃗J⃗E][ −]_ _[ρ][b][Cp][b][w][b]_ [(] _[T]_ _[−]_ _[T][b]_ [) +] _[ Q][m]_ [ +] _[ Q][e]_ (3.1)

_∂t_ [=] _[ ∇]_ _[λT]_

A Equação 3.2 da condutividade média DC, a qual é lei de Ohm (3.3) aplicada na equação de

continuidade estacionária.

_Qdc_ =

_[|]_ [=]

_σ_ _[|][⃗J]_ _σ_

_[|]_ [=] _[ σ]_ _[| ∇][V]_ _[|]_ (3.2)
_σ_ _[|][ σ⃗E]_

_J_ = _σ⃗E_ (3.3)

No modelo havia duas variáveis independentes, a temperatura ( _T_ ) e tensão elétrica ( _V_ ). O

modelo tenta aproximar o comportamento do corpo humano quanto às variações de temperatura e

--- end of page=27 ---
## Página 29
seus reflexos em todos os outros sistemas, como nossa constituição é basicamente água[40], temos

um comportamento similar que é alterado por causa de sais e metais presentes nas células.

Portanto, as características de perfusão e condutividade elétrica variam muito conforme a

temperatura se eleva. Isto é importante se levarmos em conta que - eletrodo do cateter gera calor
devido à RF, podendo chegar a temperaturas de mais de 130 _[◦]_ C(403,15 K).

Se a temperatura aumentar rapidamente e mantiver-se acima de 100 _[◦]_ C(373,15 K), as células ao

redor do cateter serão carbonizadas, passando a não mais transmitir calor e bloqueando a corrente,

pois sua resistividade (1/ _σ_ ) tende ao infinito e condutividade ( _σ_ ) tende a zero, sendo inversamente

proporcionais, conforme a Equação 3.3. Não atingindo - objetivo proposto que é irradiar calor

para a maior área possível, atingindo a área alvo corretamente[5]. Devemos ainda ter em mente

que vasos sanguíneos próximos à área ablação afetam - efeito térmico da ablação por RF[41].

O tempo de simulação foi estabelecido em 900 segundos, pois os procedimentos de ablação por

RF levam de 10 a 15 minutos[1].

**3.2.1** **O** **cateter**

O sistema típico de um cateter de ablação por RF utiliza uma potência entre 30 e 50 watts com

uma frequência de onda entre 400 e 500 kHz. As temperaturas geradas em sua ponta (eletrodo
de ablação) são de 60 à 90 _[◦]_ C(333,15 à 363,15 K), não ultrapassando os 105 _[◦]_ C(378,15 K). A

criação deste dipolo é realizado por meio da ligação de um terminal terra (pólo terra) no paciente,

geralmente externamente e na pele, próximo à região do coração nas costas do paciente. O outro

pólo está dentro do átrio-esquerdo do paciente no eletrodo de ablação do cateter que gera - efeito

_Joule_ e permite a queima de regiões específicas do átrio e coração. Em geral, junto ao eletrodo de

ablação há um termistor que informa a temperatura do eletrodo durante a sua operação. Visando

complementar sua funcionalidade, pode-se utilizar ao longo do cateter eletrodos para monitorar ECG do paciente ao longo do procedimento para prevenir eventuais paradas cardíacas e verificar

a redução de arritmias, sem interferir na temperatura do eletrodo na ponta do cateter.

O cateter modelado tem um diâmetro de 4 mm, valor obtido do produto da _SteeroCath_, modelo

2031L, marca _Boston_ _Scientific_ .

O efeito de ablação por RF do cateter foi realizado por meio da Equação 3.2. A Tabela 3.1

detalha os valores da condutividade elétrica adotados na simulação em seu subdomínio.

Tabela 3.1: Parâmetros das estruturas no subdomínio da equação de condutividade média DC.

|Nome da estrutura|σ [S·m−1]|
|---|---|
|Cateter|1e-5|
|Eletrodo|4e6|
|Sangue, Saliva e Tecidos|_σ_(_T_)|

Para modelar a variação da condutividade elétrica _σ_ ( _T_ ) nos tecidos, utilizamos a Equação 3.4

1Eletrocardiograma

--- end of page=28 ---
## Página 30
com a temperatura variando de 37 _[◦]_ C(310,15 K) até 100 _[◦]_ C(378,15 K), onde temos um aumento

linear da condutividade elétrica.

Após a temperatura de 100 _[◦]_ C(378,15 K) até 105 _[◦]_ C(383,15 K) ocorre a carbonização dos

tecidos e há queda linear do _σ_ para 0 (Equação 3.5), passando a não mais conduzir corrente e

cessando - efeito _Jaule_, conforme a Figura 3.2.

_σ_ ( _T_ ) = 0 _,_ 333 + (0 _,_ 02(0 _,_ 333( _T_ _−_ _T_ 0))) _,_ 37 _≤_ _T_ _<_ 100 ( _[◦]_ _C_ ) (3.4)

_σ_ ( _T_ ) = 0 _,_ _T_ _≥_ 105 ( _[◦]_ _C_ ) (3.5)

Figura 3.2: Variação do _σ_ x temperatura.

Para as variáveis de contorno, Figura 3.3, foi definido: - terra no contorno externo ( **I** ); as

paredes do átrio, esôfago, gordura, saliva e - corpo do cateter com condutividade( **II** ); a ten
são no eletrodo do cateter controlada pelo PI( **III** ); e isolamento elétrico no contorno externo do

cateter( **IV** ), detalhado conforme a Tabela 3.2.

Tabela 3.2: Parâmetros de contorno para condutividade média DC.

|Núm. estrutura|Terra|Continuidade|Pot. elétrico|Isol. elétrico|
|---|---|---|---|---|
|I|Sim|Não|0|Não|
|II|Não|Sim|0|Não|
|III|Não|Não|_V_ (_T_,t)|Não|
|IV|Não|Não|0|Sim|

O controle da tensão no domínio do eletrodo do cateter foi exercido por um controlador PI ,

onde - ponto de controle estava localizado à 2,5 mm da ponta do eletrodo (T11 na Figura 3.8).

Na Equação 3.6, - _kp_ é - controlador proporcional e - _ki_ é - controlador integral. Definimos que

2Controle Proporcional e Intergral

--- end of page=29 ---
## Página 31
Figura 3.3: Condições de contorno para condutividade média DC.

- cateter deveria iniciar com uma tensão de 10 volts, a variável de controle seria a temperatura. A
temperatura de controle do PI a ser atingida seria 60 _[◦]_ C(333,15 K), devendo - PI gerar os devidos

ajustes na tensão.

- _t_

_V_ ( _T, t_ ) = _kp ·_ ( _T_ _−_ _Tset_ ) + _ki ·_

( _T_ _−_ _Tset_ ) _dt_ (3.6)

**3.2.2** **A** **modelagem** **das** **estruturas** **da** **equação** **de** **biotransferência** **de** **calor**

O modelo desenvolvido teve como parâmetros a segregação em vários tecidos, como já men
cionado, a Tabela 3.3 apresenta os valores utilizados para cada estrutura para o sistema de equação
de biotransferência de calor, utilizados em seu subdomínio . A modelagem do sangue foi consid
erada como gel agar-agar, não aparecendo na Figura 3.5.

Tabela 3.3: Parâmetros das estruturas no subdomínio da equação de biotransferência de calor.

|T [◦C]<br>0|h [W · m−2K−1]|T [◦C]<br>inf|
|37|0|0|
|0|0|0|
|0|500|37|
|0|500|37|
|0|100|37|

Definimos as condições de contorno para a sistema de equação de biotransferência de calor

337 _◦_ C = 310,15 K

--- end of page=30 ---
## Página 32
conforme a Figura 3.4, seguindo - detalhamento das estruturas segundo suas características de

acordo com a Tabela 3.4, com _Qe_ e _Qm_ nulos.

Figura 3.4: Condições de contorno para equação de biotransferência de calor.

Tabela 3.4: Parâmetros de contorno da equação de biotransferência de calor.

|Estrutura|λ [W·m−1K−1]|ρ [kg·m−3]|Cp [kJ·kg−1K−1]|ρ b [kg·m−3]|Cp b [kJ·kg−1K−1]|w b [s−1]|
|---|---|---|---|---|---|---|
|Eletrodo|18|6540|840|0|0|0|
|Cateter|0,026|70|1045|0|0|0|
|Sangue|0,543|0|0|1000|4180|0,0064|
|Saliva(_H_2_O_)|0,61|997,05|75,338|0|0|0|
|Parede do átrio|0,512|1060|3600|1000|4180|0,0064|
|Esôfago|0,512|1060|3600|1000|4180|0|
|Gordura|0,512|1060|3600|0|0|0|

**3.2.3** **Resultados**

A simulação deste modelo foi realizada em uma máquina com processador AMD Turion 64 bits

X2 de 1.9 GHz de clock, sistema operacional de 64 bits e 3 GB de memória RAM, levando aprox
imadamente de 10 à 15 minutos para simular os eventos, evidenciando a complexidade do sistema

em termos de variáveis independentes durante a solução das equações diferenciais da condutividade

média DC e biotransferência de calor.

A Figura 3.5 mostra - resultado da simulação após os 15 minutos de aplicação de calor por

ablação de RF. Vemos que a temperatura no ponto onde a ponta do eletrodo toca nos tecidos é

--- end of page=31 ---
## Página 33
mais alta, dispersando - calor através do interior do átrio. Desta forma, a quantidade de calor

que se irradia através da parede do átrio é suficiente para causar lesão permanente no tecido.

Como quase não há gordura entre - átrio e - esôfago temos uma absorção quase uniforme do calor

emanado pelo cateter, - átrio e - esôfago. Contudo, vemos que à medida que nos afastamos da

linha central, temos um decaimento acentuado do calor.

Notamos que há uma intensificação da temperatura na parede do esôfago durante - procedi
mento, indicando possível lesão entre - átrio e esôfago, surgindo a fístula átrio-esofágica.

Figura 3.5: Resultado de ablação por RF após 900 segundos.

Para os valores de _kp_ =0,285 e _ki_ =0,057, temos a seguinte resposta da temperatura no modelo,

como ilustra a Figura 3.6.

Como resposta em tensão temos a Figura 3.7, onde observamos um _overshoot_ de tensão seguido

por um tempo de assentamento na ordem de 300 segundos.

Os valores que buscamos estão relacionados aos termistores fixados a 5 mm de distâncias cada

um, dentro do esôfago. O termistor central está no centro do alinhamento átrio e esôfago. A

Figura 3.8, mostra a localização dos termistores no esôfago (T1 à T5), os pontos de interesse de

temperatura entre - átrio e - esôfago (T6 à T10), - ponto de controle do PI (T11) e - ponto na

ponta do eletrodo (Tc) que toca a parede do átrio.

Na Figura 3.9 temos os valores apresentados pelo cateter esofágico ao longo do tempo para

cada termistor (T1 à T5).

Como resultado das simulações, temos os valores de referência do cateter no esôfago (T1 à T5)

e - valor entre a parede externa do átrio e - esôfago (T6 à T10), sendo a distância entre ambas

de 11,25 mm. A Tabela 3.5 apresenta os valores da temperatura após 900 segundos para vários

pontos de interesse (T1 à T11).

O Capítulo 4 apresenta a evolução das temperaturas nos primeiros 300 segundos de simulação,

--- end of page=32 ---
## Página 34
Figura 3.6: Variação da temperatura em 900 segundos.

Figura 3.7: Variação da tensão elétrica em 900 segundos.

em intervalos de 15 e 30 segundos na Tabela 4.1.

--- end of page=33 ---
## Página 35
Figura 3.8: Localização dos termistores no modelo.

Figura 3.9: Temperatura termistores x tempo.

Tabela 3.5: Valores de temperatura ao longo do esôfago e átrio após 900 segundos.

|0mm [◦C]|5mm [◦])|10mm [◦C]|15mm [◦C]|
|---|---|---|---|
|(T1) 51,14|(T2) 54,09|(T3) 55,24|(T4) 54,03|
|(T6) 51,11|(T7) 58,35|(T8) 63,21|(T9) 58,28|
|-|-|(T11) 60,01|-|

--- end of page=34 ---
## Página 36
--- end of page=35 ---
## Página 37
## **Capítulo 4**

# **Cateter esofágico**

### **4.1 Introdução**

O desenvolvimento de um cateter esofágico partiu da necessidade de se evitar o problema de fís
tula átrio-esofágica durante - procedimento de ablação cardíaca no átrio esquerdo. A metodologia

adotada, assim como os procedimentos para validação do artefato, são descritos neste capítulo.

O cateter esofágico proposto foi composto por um tubo cirúrgico com 5 termistores tipo NTC

em seu interior, uma placa de acondicionamento de sinais, com amplificador operacional, uma placa

de quantização de 10 bits, uma placa USB para conexão com PC e um software para plotagem dos

sinais adquiridos.

Ao final, obtivemos sucesso no desenvolvimento do artefato, com testes em ambiente controlado[43].

### **4.2 O Cateter**

O cateter adotado deveria ser flexível e permitir reuso. Ao analisarmos os materiais disponíveis

para o corpo do cateter, adotamos um cateter cirúrgico de polietileno reforçado com malha cruzada,

com 1 m de comprimento e 4 mm de diâmetro; este cateter deveria suportar temperaturas de 25

_◦_ C a 100 _◦_ C e desinfecção com produtos de assepsia1, sem perder suas propriedades físicas.

O uso de polietileno em aplicações biomédicas é bem difundido. Devido às suas propriedades

físicas, que incluem a biocompatibilidade com tecidos, além de manter suas características mecâni
cas, sendo utilizados desde a década de 30 na medicina[44].

Dentro do cateter, utilizamos 5 termistores do tipo NTC com - tamanho de 1 mm. Os termi
stores adotados possuem:

_•_ resposta rápida em torno de 0,1 segundo;

_•_ excelente ciclo térmico e alta confiabilidade; e

1Ausência completa de microorganismos patogênios em um ambiente, com a finalidade de evitar a ocorrência de

infecções.

--- end of page=36 ---
## Página 38
_•_ suportam temperaturas de -50 _[◦]_ C a 110 _[◦]_ C.

Figura 4.1: Cateter esofágico.

A área coberta pelos termistores foi de 2,5 cm _±_ 0,25 cm na altura do átrio-esquerdo, envolvendo

grande parte da área de contato entre o átrio e o esôfago. A Figura 4.1 mostra o esquema do cateter.

Para definição deste requisito, observamos outros trabalhos[9, 11, 12] onde percebemos a uti
lização de até 3 termistores, reduzindo a área coberta e aumentando a possibilidade de formação

de lesão nos tecidos.

O cateter, após 1 m de seu comprimento, foi soldado a um tubo rígido ligado a um DB9 . O

esquema dos pinos utilizado foi - seguinte: dos pinos de 1 à 5 ligamos os termistores e no pino 9

- terra, este comum a todos os termistores.

A Figura 4.2 mostra - aspecto final do cateter desenvolvido, com detalhe para os termistores

no interior do tubo de polietileno e - fechamento com resina na ponta do cateter esofágico.

Figura 4.2: Cateter esofágico desenvolvido.

2Serial Communications D-Shell Connector, 9 Pins

--- end of page=37 ---
## Página 39
### **4.3 A aquisição de dados**

A aquisição de dados demandou o desenvolvimento de uma placa de circuito impresso que teria

- papel de condicionar e amplificar os valores das resistências dos termistores. Cada termistor teve
uma ponte de _Wheatstone_ , que condicionou - valor de resistência dos sinais (ohms) para tensão

(volts). Em seguida, este sinal foi acoplado a um amplificador operacional de instrumentação que

era - responsável por amplificar - sinal de entrada para valores de tensão de 0 a 4,5 volts. O
amplificador operacional utilizado foi o INA326 do tipo SMD . A Figura 4.3 mostra a placa criada

com os componentes.

Figura 4.3: Placa de acondicionamento e amplificação de sinais.

Ligado à placa amplificadora, conectamos uma solução que integrava um microcontrolador com
conexão USB . A solução adotada foi da _DLP designer_, modelo DLP 2232 PB-G, uma placa de uso
genérico com 8 canais de A/D, que possuiu código aberto, fornecendo DLLs para programação

em várias linguagens diferentes, tais como C++, Visual C++, Visual Basic e outros.

A placa de aquisição em cada um de seus canais tem 10 bits de resolução gerando 2 níveis,
ou seja, 1024 níveis, - que se traduz para tensões de 0 a 4,5 volts em 4 _,_ 4 _e−_ 3 volts/nível. A

taxa máxima de amostragem suportada pelo hardware é de 32000 amostras por segundo, mas nós

estabelecemos a taxa de amostragem necessária em 10 amostras por segundo.

### **4.4 Interface gráfica**

A interação com - usuário requer atenção para que os comandos e as informações estejam

visíveis e destacadas facilitando a operação do equipamento.

3A ponte de Wheatstone é um dispositivo elétrico usado como medidor de resistências elétricas. O circuito é

composto por uma fonte de tensão, um galvanômetro e uma rede de quatro resistores, sendo três destes conhecidos.

Para determinar a resistência do resistor desconhecido os outros três são ajustados e balanceados até que a corrente

elétrica no galvanômetro caia a zero. [http://pt.wikipedia.org/wiki/Ponte_de_Wheatstone]

4Surface Mount Device
5Universal Serial Bus, conexão capaz de chegar a valocidades de até 480 Mb/s
6Dynamic Link Library - biblioteca de funções ou dados executáveis, geralmente utilizado para permitir a comu
nicação entre hardware e driver (computador)

--- end of page=38 ---
## Página 40
Pensando nisto, optamos por desenvolver a interface gráfica na linguagem de programação

Visual C++. Esta linguagem permite - transporte e instalação simplificados gerando ao final um

arquivo executável, cabendo ao usuário a tarefa de instalar os arquivos da placa de aquisição USB.

A interface gráfica utilizou - conceito de Janela de Diálogo, como em aplicativos windows. Assim,

desenvolvemos um ambiente amigável e de fácil execução.

A janela do _software_ é de fácil compreensão, mostrando os valores de cada termistor de forma

gráfica para os últimos 10 minutos, - valor em tempo real com a média dos termistores e - tempo

decorrido de monitoramento. A janela possuiu apenas os botões necessários a operações simples

como iniciar, parar (podendo ser pausado e reiniciado), salvar e fechar. Os valores da temperatura
variam de 25 _[◦]_ C a 65 _[◦]_ C. A Figura 4.4 mostra a tela desenvolvida.

Figura 4.4: Interface gráfica projetada.

À medida que a temperatura no esôfago é alterada, as cores dos gráficos se alteram em três

níveis diferentes: verde, amarelo e vermelho. Para definir estes valores de temperatura, usamos os

dados obtidos no Capítulo 3 com simulação em elementos finitos, gerando a Tabela 4.1.

O software foi configurado para gravar até 10 horas de utilização, tempo que, se necessário,

poderia ser alterado no código do software. O formato adotado para - arquivo de saída foi CVS , por ser lido facilmente no Excel ou Matlab. O arquivo era composto por 10 colunas com

informações de temperatura e tensão de cada termistor.

### **4.5 Calibração e resultados**

O processo de calibração do equipamento foi realizado em um banho térmico com temperaturas
variando de 25 _[◦]_ C à 75 _[◦]_ C em conjunto com um termômetro de precisão 0,01 _[◦]_ C, com base

nos valores de tensão oriundos do cateter e da temperatura marcada no termômetro de precisão,

obtivemos dados para gerar uma tabela com os valores de temperatura de acordo com as tensões,

gerando pontos de interpolação a cada 0,5 volts.

7Comma Values Separated

--- end of page=39 ---
## Página 41
Tabela 4.1: Cores x temperatura no átrio e esôfago de 0 à 300 segundos.

|Cor|Tempo(s)|T esôfago(◦C)[K]|T átrio-esôfago(◦C)[K]|T eletrodo(◦C)[K]|
|---|---|---|---|---|
|Verde|0|37,00[310,15]|37,00[310,15]|37,00[310,15]|
|Verde|15|37,22[310,37]|37,94[311,09]|37,30[310,45]|
|Verde|30|37,92[311,07]|41,14[314,29]|38,21[311,36]|
|Amarelo|45|39,02[312,17]|46,36[319,51]|39,57[312,72]|
|Vermelho|60|40,19[313,34]|51,65[324,80]|40,86[314,01]|
|Vermelho|75|41,18[314,33]|55,37[328,52]|41,69[314,84]|
|Vermelho|90|41,98[315,13]|57,45[330,60]|42,10[315,25]|
|Vermelho|105|42,63[315,78]|58,30[331,45]|42,19[315,34]|
|Vermelho|120|43,21[316,36]|58,55[331,70]|42,14[315,29]|
|Vermelho|150|44,34[317,49]|58,70[331,85]|41,97[315,12]|
|Vermelho|180|45,47[318,62]|59,20[332,35]|41,91[315,06]|
|Vermelho|210|46,54[319,69]|59,87[333,02]|41,90[315,05]|
|Vermelho|240|47,49[320,64]|60,43[333,58]|41,89[315,04]|
|Vermelho|270|48,35[321,50]|60,85[334,00]|41,85[315,00]|
|Vermelho|300|49,13[322,28]|61,18[334,33]|41,82[314,97]|

Os dados foram então validados utilizando a metodologia ANOVA , onde obtivemos uma acurácia de 0,05 _[◦]_ C com P _<_ 0 _,_ 05. A Figura 4.5 mostra os resultados obtidos.

Figura 4.5: Curva de calibração típica.

8Análise de Variações (ANOVA) - Acrônimo de Analysis of Variance. Uma técnica estatística para

análise de dados experimentais. Ela subdivide a variação total de um conjunto de dados em partes com
ponentes, com sentido relacionado a fontes específicas de variação, a fim de testar uma hipótese sobre os

parâmetros do modelo, ou para estimar componentes de variação. Há três modelos: fixa, aleatória e mista.

[https //www2.neogrid.com.br/suporte/Help/pt_BR/glossario_ecs.htm]

--- end of page=40 ---
## Página 42
--- end of page=41 ---
## Página 43
## **Capítulo 5**

# **Evidência experimental de condução** **hiperbólica de calor em agar**

### **5.1 Introdução**

As cirurgias de ablação em tecidos são dispendiosas e podem colocar em risco os pacientes

submetidos a elas[1]. Portanto, para simular os procedimentos cirúrgicos e poder prever eventuais

efeitos colaterais, como fístulas[10], queima de tecidos sadios[41] e não destruição dos tecidos

problemáticos[1], adota-se a simulação utilizando modelagem por elementos finitos - FEM[45].

Infelizmente, a FEM é dependente de parâmetros e configurações, como modelos matemáticos de

sistemas físicos, biológicos, químicos, de tecidos e órgãos.

A literatura tem tentado e tem gerado alguns trabalhos de modelagem matemática[46, 47] para

sistemas biológicos, mas estes modelos são aproximações[48], algumas vezes, rústicas de estruturas

e sistemas complexos que envolvem várias variáveis independentes, principalmente em sistemas

biológicos, os quais são altamente dependentes da temperatura como fator de controle, alterando

suas características e modificando - comportamento de estruturas e sistemas.

Como referência sabemos que a água como base dos sistemas biológicos é altamente variável

com a temperatura, alterando suas propriedades físico-químicas conforme varia a temperatura[49].

Buscamos obter uma base de dados sobre difusividade térmica e tempo de relaxamento de

tecidos e materiais conhecidos, desenvolvendo um equipamento capaz de mensurar estes valores a

partir de amostras[50]. Os sistemas biológicos muitas vezes seguem a lei de Fourier para condu
tividade térmica, mas, em alguns casos, este modelo não se adequa, levando-nos a adotar o modelo

de não Fourier. Nossos testes visam, a partir de amostras de gel agar-agar, demonstrar que a lei

de não Fourier se aplica à água e logo à tecidos, uma vez que a água é - principal meio líquido da

célula, presente em concentrações que variam entre 75 % e 85 %.

### **5.2 Modelagem e Metodologia**

Em geral, a lei de Fourier é usada para representar o fluxo de energia atravessando as fronteiras

de um sólido. Esse fluxo se dá por meio de uma equação diferencial de energia para condução de

--- end of page=42 ---
## Página 44
calor e é obtida utilizando - limite da expressão quando - volume infinitesimal tende a zero,

esta expressão em conjunto com as condições de contorno, representam - modelo matemático do

processo de condução de calor no sólido.

A lei básica que governa a condução de calor, expressa em termos de quantidades macroscópicas,

foi proposta por Fourier em 1811. A distribuição de temperatura em um material é considerada uma
função da posição e do tempo, ou seja, _T_ ( _x, y, z, t_ ). Fourier postulou que a taxa de transferência

de calor por unidade de área da superfície é proporcional ao gradiente de temperatura normal à

superfície, podendo ser expresso pela Equação 5.1.

_q_ ̇ _′′_ =

_Q_ ̇ _[∂T]_ (5.1)
_A_ [=] _∂η_

Onde _η_ é a coordenada perpendicular à superfície através da qual calor é transferido e _q_ [ ̇] _′′_ é a

taxa de transferência de calor por unidade de área, denominado de _fluxo_ _de_ _calor_ ( _W/m_ ), sendo

que um sinal de igualdade é obtido introduzindo-se a condutibilidade térmica do material, _λ_ . A

lei de Fourier torna-se a Equação 5.2[51].

_′′_ = _−λ_ _[∂T]_

_q_ ̇

(5.2)
_∂η_

O movimento da Equação 5.2 com conservação de energia é descrito pela Equação clássica do
calor parabólico 5.3, onde _α_ = _ρλc_ [é] [a] [difusividade] [térmica,] _[ρ]_ [é] [a] [densidade,] _[c]_ [é] [a] [capacidade]
térmica e Δ é - Laplaciano. Esta equação fornece a solução das temperaturas implicando em uma

velocidade infinita de propagação de calor.

_α_ Δ _T_ = _[∂T]_ (5.3)

_∂t_

Visando eliminar o paradoxo da equação 5.3 e que para alguns materiais a teoria de Fourier para

condução de calor não tem sua acurácia bem descrita, os trabalhos de Cattaneo[52] e Vernotte[53]

propuseram uma solução dependente do tempo para - modelo de relaxamento de fluxo de calor

para sólidos, os quais, foram seguidos de outros trabalhos[54, 55, 56].

Entretanto, a modelagem do tempo de relaxamento pelo método de não Fourier é objeto de

muita controvérsia quanto aos resultados e acurácia[55, 57], por ser difícil experimentalmente obter

bons resultados.

No presente trabalho, propusemos obter os valores da condutibilidade térmica e tempo de

relaxamento para gel agar-agar, utilizando a Teoria de não Fourier.

Tomando como base a teoria de não Fourier postulada por Cattaneo e Vernotte, temos a

Equação 5.4.

(5.4)
_∂η_

_q_ ̇ _′′_ + _τ_ 0

_∂q_ [ ̇] _′′_

_q_

_∂t_ [=] _[ −][λ∂T]_ _∂η_

_′′_

A Equação 5.4 é obtida pela aplicação da fórmula de Taylor para séries infinitas, aproveitando-se

apenas - primeiro e segundo termos da série e despresando os demais termos, conforme a Equação

--- end of page=43 ---
## Página 45
5.5. Este passo foi utilizado por Incropera et al. para demonstrar a taxa de condução de calor

perpendicular à superfície de controle.

_ft_ + _dt_ = _f_ ( _t_ ) + _[∂f]_ [(] _[t]_ [)] (5.5)

_∂t_ _[dt]_

Aplicando - mesmo princípio da Equação 5.4, temos a Equação de transporte de calor hiper
bólica 5.6.

_α_ Δ _T_ = _[∂T]_

_∂t_ [+] _[ τ]_

_α_ Δ _T_ = _[∂T]_

_∂_ _T_

(5.6)
_∂t_

Para podermos calcular os valores do tempo de relaxamento ( _τ_ ) e difusividade térmica ( _α_ ),

nós devemos estabelecer as condições de contorno e os valores iniciais da equação diferencial.

Estabelecemos então que - plano será semi-infinito e unidimensional para a transferência de calor

hiperbólica, gerando a Equação 5.7.

_α_ _[∂]_ _[T]_

_∂t_ [+] _[ τ]_

_[∂]_ _[T]_ _[∂T]_

_∂x_ [=] _∂t_

_∂_ _T_

(5.7)
_∂t_

_∂_ _T_

Definindo as condições iniciais de contorno para - lado inicial, Equação 5.8 e para - lado

infinito, Equação 5.9.

_T_ ( _x_ = 0 _, t_ ) = _Tm_ + ( _T_ 0 _−_ _Tm_ ) _cos_ ( _ωt_ ); (5.8)

_T_ ( _x_ = _∞, t_ ) = 0; (5.9)

Temos a Equação 5.7 reduzida para a Equação 5.10.

_[−]_ _[T][m]_ [)]
_α_ _[∂]_ [(] _[T]_

+ _τ_ 0
_∂t_

_[−]_ _[T][m]_ [)] = _[∂]_ [(] _[T]_ _[−]_ _[T][m]_ [)]

_∂x_ _∂t_

_∂_ ( _T_ _−_ _Tm_ )

(5.10)
_∂t_

Chamando Υ = ( _T_ _−_ _Tm_ ) e utilizando - método da diferença de temperatura, a Equação 5.8 é
escrita como a Equação 5.11, com Υ0 sendo a amplitude de oscilação complexa.

Υ( _x_ = 0 _, t_ ) = Υ0 _exp_ _[iωt]_ ; (5.11)

Se considerarmos a condição de contorno, Equação 5.9 na Equação 5.11 temos a Equação 5.12,
onde _f_ ( _x_ ) é a função que descreve - comportamento da temperatura no ambiente complexo.

Υ( _x, t_ ) = _f_ ( _x_ ) _exp_ _[iωt]_ ; (5.12)

Assumindo a Equação 5.12, podemos reduzir a Equação diferencial 5.10 para a forma da

Equação 5.16, conforme demonstram as Equações 5.13, 5.14 e 5.15.

--- end of page=44 ---
## Página 46
_α_ _[∂]_ _[f]_ [(] _[x]_ [)] _[exp][iωt]_

+ _τ_ 0
_∂t_

_[x]_ [)] _[exp][iωt]_ = _[∂f]_ [(] _[x]_ [)] _[exp][iωt]_

_∂x_ _∂t_

_∂_ _f_ ( _x_ ) _exp_ _[iωt]_

(5.13)
_∂t_

_∂_ _f_ ( _x_ ) _exp_ _[iωt]_

_∂_ _f_ ( _x_ ) _exp_ _[iωt]_

_α_ _[iωexp][iωt][ −]_ _[τ]_

_f_ ( _x_ )

_x_ ) _exp_ _[iωt]_ = _[f]_ [(] _[x]_ [)]

_∂x_ _α_

_f_ ( _x_ )

(5.14)
_α_ _[ω]_ _[exp][iωt]_

_∂_ _f_ ( _x_ )

_α_ _[−]_ _[τ]_

_f_ ( _x_ )

= _f_ ( _x_ )( _[iω]_
_∂x_ _α_

_ω_

(5.15)
_α_ [)]

= 0; (5.16)

_∂_ _f_ ( _x_ )

_−_ _f_ ( _x_ )
_∂x_

_iω_
_α_ _[−]_ _[τω]_ _α_

Onde _f_ ( _x_ ) tem a seguinte solução geral 5.17.

_−x_

_f_ ( _x_ ) = _C_ 1 _exp_

_x_

+ _C_ 2 _exp_

_iω_

_iω_

_α_ _[−]_ _[τω]_ _α_

_iω_

_iω_

_α_ _[−]_ _[τω]_ _α_

; (5.17)

_α_

_α_

Substituindo _f_ ( _x_ ), Equação 5.17, na Equação 5.12 por Υ0 com a condição de contorno da

Equação 5.9, temos a Equação 5.18.

_iωt−x_

Υ( _x, t_ ) = Υ0 _exp_

_iω_

_iω_

_α_ _[−]_ _[τω]_ _α_

; (5.18)

_α_

Utilizando a parte real da solução temos a distribuição de temperaturas descrita na Equação

5.19,

~~_[ωκ]_~~

2 _α_ [)] _cos_ _ωt −_ _x_

~~�~~
; (5.19)

Υ( _x, t_ ) = Υ0 _exp_ [(] _[−][x][√]_ ~~_[ωκ]_~~ 2 _α_

_ω_

2 _ακ_

onde _κ_ =

( _τω_ ) + 1 _−_ _τω_ .

A taxa de amplitude é calculada pela Equação 5.20.

_A_ = _exp_ [(] _[−][x][√]_ ~~_[ωκ]_~~ 2 _α_ [)] ; (5.20)

A diferença de fase é calculada pela Equação 5.21.

_ω_

_D_ = _x_ (5.21)

2 _ακ_ [;]

A difusitividade térmica ( _α_ ) é dada pela Equação 5.22.

�2
_κ_ = _[ω]_

- _x_

_D_

�2 1
(5.22)
_κ_ [;]

_α_ = _[ω]_

- _x_

ln _A_

A constante _κ_ pode ser determinada pela Equação 5.23.

--- end of page=45 ---
## Página 47
_κ_ = [ln] _[ A]_ (5.23)

_D_ [;]

O tempo de relaxamento ( _τ_ ) é determinado a partir do valor de _κ_ pela Equação 5.4.

_τ_ = [1 _−_ _κ_ ] (5.24)

2 _ωκ_ [;]

Se - limite de _τ_ _→_ 0, nós reduzimos a solução à condição para Fourier no plano semi-infinito

médio com condição de contorno oscilatória, Equação 5.25.

~~_[ω]_~~

2 _α_ [)] _cos_ _ωt −_ _x_

; (5.25)

Υ( _x, t_ ) = Υ0 _exp_ [(] _[−][x][√]_ 2 ~~_[ω]_~~

~~�~~
_ω_

2 _α_

### **5.3 Modelo experimental**

Para realizar as mensurações de amplitude e fase, nós desenvolvemos um artefato constituído

em quatro partes: quatro termopar, um computador com placa de aquisição de dados e software,

um gerador de funções e uma caixa contendo gel agar-agar na concentração de 2,5 %, conforme

ilustra a Figura 5.1, com as partes que a compõem descritas a seguir.

Figura 5.1: Esquema do equipamento desenvolvido.

Nós adotamos agulhas, **(a)**, com termopar de 26 gauges(26 gauge, MT-26/4, Physitemp,

Clifton, NJ) para inserir no gel agar-agar visando mensurar as temperaturas ao longo do gel,

as quais estariam com suas distâncias fixas ao longo do experimento.

A aquisição e processamento dos sinais de temperatura foi realizado por meio de uma placa de

aquisição do tipo PCMCIA (DAQCard-6036E, National Instruments, Austin, TX) a qual estava

ligada a um notebook. Esta placa, por sua vez, estava ligada a uma caixa de condicionamento de

sinais (SC-2345, National Instrument, Austin, TX) que continha os circuitos de acoplamento dos

termopar (NI SCC-TC Series Thermocouple Input, SCC-TC01, National Instrument, Austin, TX).

--- end of page=46 ---
## Página 48
A placa de aquisição, **(b)**, foi configurada com uma taxa de amostragem de 10 Hz. A gravação

e controle dos dados obtidos pela placa de aquisição foi realizada por meio do software Labview

(National Instrument, Austin, TX).

A peça mais importante e complexa, foi a caixa, **(c)**, que recebeu as amostras de gel agar-agar.

Esta caixa deveria isolar a amostra em seu interior do ambiente externo, para que a temperatura

externa não alterasse os experimentos.

A temperatura externa foi configurada conforme a temperatura ambiente do local do inicio
do experimento, neste caso, em torno de 23 _[◦]_ C no dissipador no topo da caixa. A única fonte

não constante de temperatura deveria ser - fundo da caixa, que estaria gerando uma onda de

temperatura senoidal.

Para garantir estes requisitos, a caixa foi construída com seu exterior em alumínio, e suas

paredes internas com acrílico transparente(polímero) por ter uma baixa transmissão de calor. O

fundo interno da caixa foi construído com uma placa de alumínio envolvendo as placas de acrílico

e uma peça de cobre na parte interna da caixa, aderido a placa de alumínio com resina epóxi

condutora térmica. Esta configuração visava uma melhor distribuição da temperatura na amostra.

Entre a parede interna e externa adotamos lã de rocha ( _λ_ = 0,08 [ _W · m_ _[−]_ _K_ _[−]_ ]) como isolante

térmico da caixa. Como gerador do seno de temperatura utilizamos um dispositivo Peltier (Danvic

Equipment, São Paulo, Brazil), **(d)**, o qual foi acoplado embaixo da caixa junto à placa de alumínio.

Para mensurar a temperatura no fundo caixa, da onda gerada, foi utilizado um quinto termopar

(IT-18, Physitemp, Clifton, NJ), chamado T0 na Figura 5.2.

Figura 5.2: Detalhe do posicionamento dos termopares.

A temperatura dos dois dissipadores foi mantida constante com dois banhos térmicos que

bombeavam água. O dissipador superior, **(e)**, visava manter a temperatura ambiente inicial. O

dissipador inferior, **(f)**, foi ajustado para manter uma temperatura mais baixa no lado frio do

elemento Peltier permitindo uma troca de calor eficaz e não forçando um aumento de consumo de

corrente.

Na caixa, foram executados quatro furos com diâmetro de 0,762 mm e espaçamento de 4 mm

entre cada um, em um lado da caixa, visando acomodar os quatro termopar T1 à T4, conforme a

--- end of page=47 ---
## Página 49
Figura 5.2.

Para gerar a onda senoidal, utilizamos um gerador de funções (Agilent 33320A, Santa Clara,

CA), **(g)**, com período de 10 a 15 minutos e amplitude de 1,8 volts pico-a-pico, em conjunto com

um amplificador operacional de potência, ligado ao elemento Peltier, resultando em uma onda
senoidal de temperatura com período 900 segundos e 9 _[◦]_ C pico-a-pico, de acordo com medições

em T0, conforme demonstra a Figura 5.2.

Figura 5.3: Curva original e sua curva ajustada por processo de fitting.

**5.3.1** **Aquisição** **e** **processamento** **dos** **dados**

Os experimentos levavam em média 12 _±_ 2 horas, devido à presença do transiente de temper
atura na amostra ser lento, levando pelo menos 10 horas para estabilizar a temperatura dentro da

caixa, evitando mensuração imprecisas.

Os dados obtidos foram importados e tratados por _software_ de análise matemática (Matlab,

Mathworks, Natick, MA) e as ondas de temperaturas foram reconstruídas e ajustadas por processo

de tratamento de sinais chamado _fitting_, utilizando aproximação por soma de senos de segunda

ordem, conforme a Equação 5.26 e a Tabela 5.1 com valores típicos. A Figura 5.3 apresenta um

resultado típico após 12 horas de experimento, com - sinal original e - sinal ajustado.

_y_ ( _t_ ) = _a · sen_ ( _b · t_ + _c_ ) + _d · sen_ ( _e · t_ + _f_ ) (5.26)

Para efetuar os cálculos de _α_ e _τ_, era necessário obter os valores das distâncias entre cada

termopar. Após encerrar - experimento, retirávamos a amostra de gel agar-agar e a cortávamos

em seu centro, utilizando tinta de marcação localizamos os pontos dos termopar ao longo da

amostra de gel agar-agar, usando uma régua junto à amostra, conforme a Figura 5.4. Com esta

imagem, utilizamos um _software_ gráfico (ImageJ) que permite obter as distâncias com base em

uma escala conhecida. O erro de escala foi de 0,5 mm e é procedente da utilização da régua como

referência. Adquirimos assim as coordenadas dos pontos, permitindo-nos proceder aos cálculos

destas distâncias.

--- end of page=48 ---
## Página 50
Tabela 5.1: Valores para função de ajuste de soma de senos.

|Nome|Valor|Função|
|a|(valor variável) [_◦_C]|Amplitude do seno principal|
|b|6,98e-03 [Hz]|Frequência|
|c|(valor variável) [rad]|Fase|
|d|20 [_◦_C]|_Offset_ de temperatura|
|e|6e-13 [Hz]|Frequência|
|f|1,571 [rad]|Fase|

Figura 5.4: Mensuração das distâncias entre termopares na amostra de gel agar-agar.

Com os dados da amplitude e fase obtidos do _fitting_, nos campos **a** e **c** da Equação 5.26 e as

distâncias( **d** ) entre os termopar, podemos calcular - _α_, _τ_ e _κ_ .

O cálculo da constante _κ_ foi realizado pegando-se os valores de amplitude de cada par de ondas

e dividindo-se a segunda onda pela primeira temos - valor de **A** da Equação 5.20 e subtraindo os

valores da fase da segunda onda pela primeira temos - valor de **D** da Equação 5.21. Com estes

dados calculamos - valor de _κ_ pela Equação 5.22, sendo esperados valores menores que 1, esta

constante é independente do valor da distância entre os termopar, mas é extremamente sensível a

variações na fase e amplitude dos sinais na obtenção de valores acurados.

O cálculo do tempo de relaxamento ( _τ_ ) foi realizado diretamente pela Equação 5.24 com
valor de _κ_ e _ω_, sendo _τ_ independente do valor da distância entre os termopares.

Finalmente, - cálculo da difusividade térmica ( _α_ ) utiliza - valor obtido de _κ_, _ω_ e a distância

( **d** ) entre os termopar. Utilizando a Equação 5.22 - valor de _α_, permitiu-nos verificar e validar se

os dados obtidos estão próximos ou distantes dos teóricos, guiando-nos na melhoria da acurácia e

no rigor dos experimentos.

### **5.4 Resultados**

Os resultados obtidos com os valores de _κ_ e **d**, para a difusividade térmica ( _α_ ) em gel agar-agar
de 1,3679e-7 _±_ 2,76e-9 _m_ _/s_ .

O valor teórico de 1,4559e-7 _m_ _/s_ foi obtido através da Equação 5.27, onde _λ_ é 0,6072, _ρ_ é

--- end of page=49 ---
## Página 51
997,03 e _Cp_ é 4183.

_λ_
_α_ = (5.27)
_ρCp_ [;]

Obtivemos uma diferença entre o valor teórico e o valor experimental para a difusividade térmica

em agar-agar de 6 %.

O tempo de relaxamento ( _τ_ ) para gel agar-agar obtido foi de 4,69 segundos, permitindo que

este valor seja adotado em modelos computacionais em elementos finitos, utilizando a Equação de

não Fourier 5.4, tornando-os mais realísticos e aderentes ao sistema biológicos.

--- end of page=50 ---
## Página 52
--- end of page=51 ---
## Página 53
## **Capítulo 6**

# **Conclusões**

Os objetivos desta dissertação foram: (I) desenvolver um modelo em elementos finitos para

obter dados teóricos de ablação atrial; (II) desenvolver um cateter esofágico e seu _software_ de

monitoramento, usando os dados obtidos pelo modelo em elementos finitos; e (III) desenvolver um

equipamento para obtenção do tempo de relaxamento térmico em tecidos, que permitisse evidenciar

a equação de biotransferência de calor de não-Fourier.

A nossa modelagem em elementos finitos (FEM) da ablação por RF para torna-se mais realística

levou em consideração a variação das estruturas de acordo com as alterações de temperatura, isto

é a densidade, a condutividade e a perfusão. O nosso modelo então nos permitiu obter os valores

de temperatura em diferentes pontos entre - átrio e esôfago, pois obter estas temperaturas não é

possível em cirurgias onde - coração não esteja exposto. Desta forma, usando - modelo em FEM

foi possível correlacionar a temperatura do eletrodo na parede do átrio e dentro do esôfago, em

procedimentos não invasivos, como é - caso da ablação por RF. Atingindo assim nosso objetivo.

Para trabalhos futuros em FEM, devemos buscar outras formas de controle do eletrodo, uma

vez que - controle proporcional e integral isoladamente não é suficiente para controlar a aqueci
mento do eletrodo, devido a perfusão do fluxo sanguíneo no interior do átrio. Devemos testar
algoritmo de ablação da "RITA _Medical_ _Systems,_ _Inc_ "em que a condutividade elétrica do tecido é

monitorada para evitar que atinja valores muito baixos. Outra melhoria é a utilização de modelos

probabilísticos para estimar a área efetiva de ablação, levando em consideração a média e variância

das características de cada estrutura e indivíduo.

O cateter desenvolvido atendeu às expectativas propostas, obtendo uma boa acurácia e tempo

de resposta. O _software_ era de fácil operação e manuseio. Os materiais empregados permitiam

- reuso do cateter, pois sua localização no esôfago, a princípio, não entrando em contato com
sangue do paciente.

Para trabalhos futuros há a necessidade de validar - cateter esofágico desenvolvido durante

- procedimento de ablação por RF, _in_ _vivo_, primeiramente em animais e posteriormente em hu
manos com pequenas alterações na forma de transmissão dos sinais do cateter. Permitindo-nos

comprovar sua eficácia neste procedimento, agregando informação ao médico e evitando problemas

pós-cirúrgicos ao paciente.

--- end of page=52 ---
## Página 54
Desenvolvemos um equipamento que permitiu obter - tempo de relaxamento de maneira con
fiável e com precisão usando como referência uma substância largamente usada em ablação, - gel

agar-agar, com resultados aceitáveis para este tipo de experimento. O gel agar-agar por possuir

as mesmas características da água possibilitando-nos comparar os valores tabelados da água de

acordo com a variação da temperatura em suas propriedades físico-químicas. Fornecendo-nos os

dados teóricos para que comparássemos com os resultados experimentais. Os resultados teóricos

para difusividade térmica foram 6 % divergentes dos experimentais, gerando como ganho imediato

- valor obtido de 4,69 segundos para - tempo de relaxamento de gel agar-agar, valor este que não

existia na literatura.

Para trabalhos futuros é possível obter os valores de tempo de relaxamento para outras tecidos

como coração, fígado, baço, rim, gordura, pulmão, músculos e outros. Estes valores permitiriam

utilizar modelos mais completos e realísticos de sistemas biológicos, complementando os modelos

de Fourier e não-Fourier para calor e a equação de Pennes para biotransferência de calor.
