# Batch A: neuron tables (`find`) for 9 concepts

Model: Qwen/Qwen3.5-2B (bf16, RTX 3070). Raw runner outputs, converted to Markdown. Model outputs are quoted verbatim, including broken, hostile or false text produced by steering.

## a01_find_sentiment

`python neuron_lab.py find --concept sentiment`

Started 2026-11-21 21:58:43; finished: 2026-11-21 21:59:23   exit code: 0   duration: 40 s

```
24 layers x 6144 neurons each. Recording 24 pairs ...

  1/24
  2/24
  3/24
  4/24
  5/24
  6/24
  7/24
  8/24
  9/24
  10/24
  11/24
  12/24
  13/24
  14/24
  15/24
  16/24
  17/24
  18/24
  19/24
  20/24
  21/24
  22/24
  23/24
  24/24

Top 15 neurons for positive vs. negative  (16 pairs to find, 8 held out to test)

rank  neuron      higher for      avg positi  avg negati   score  agree  held-out
   1  L10N4827    positive             0.023      -0.036    2.87   100%  yes (88%)
   2  L15N2161    negative            -0.028       0.044   -2.29   100%  yes (88%)
   3  L13N5121    negative             0.004       0.112   -2.25   100%  yes (100%)
   4  L8N1860     positive             0.045      -0.010    2.23   100%  yes (100%)
   5  L13N4939    negative             0.003       0.032   -2.17   100%  weak (50%)
   6  L13N1021    negative            -0.033       0.046   -2.16    94%  yes (100%)
   7  L17N2015    positive             0.127       0.039    2.10   100%  yes (100%)
   8  L14N4090    positive             0.069      -0.006    2.04   100%  yes (100%)
   9  L8N4559     negative            -0.040       0.056   -1.99   100%  yes (100%)
  10  L17N5244    positive             0.042      -0.066    1.95   100%  yes (88%)
  11  L13N1617    negative            -0.055      -0.002   -1.94   100%  yes (88%)
  12  L11N5694    negative            -0.058       0.019   -1.92   100%  yes (88%)
  13  L11N2454    negative            -0.043       0.019   -1.92   100%  yes (75%)
  14  L14N1127    positive             0.135      -0.079    1.86    94%  weak (62%)
  15  L14N4908    positive             0.010      -0.040    1.83   100%  weak (62%)

What the top 5 push the model toward (logit lens, approximate):
  L10N4827    up:   灭   unless  rops  ieno  alian   accountability   punishment  orsche  ekin  作
              down: inite  一时  ané  ravi   underst  加斯  百余  值得   cres  ANDOM
  L15N2161    up:   taa  cont  hart   INTE  atelj  牡   functional  th  غيل   bisc
              down: iw  万余元  ters  eous   Cer  icot  ikai  พง  ParseException  fw
  L13N5121    up:   orted  告   worse  unting  _invalid  гни  olak   INVALID  спорта   Wrong
              down: check  检查   check  Check   Checked  ucas  如果没有  以防   Check   Checks
  L8N1860     up:   曾获  وائ  ск  until  ič  اط  eee  gett   عل  cev
              down: FS  基础知识  绝对不能  mapped  样的  確保  apping  紧   winnen  ukes
  L13N4939    up:   背  代   vi  相  代人  广  _-  端  摆   pam
              down: undry  stile  nud  RESH  亳  ads  ích  >window  专业和  OTTO

How to read this:
  score     how consistently the neuron separates the two sides (higher = cleaner)
  agree     share of pairs where it pointed the right way
  held-out  does it still work on the pairs it was NOT chosen with? Trust the 'yes' ones.

Next:  python neuron_lab.py inspect --concept sentiment --rank 1
       python neuron_lab.py steer --concept sentiment --rank 1 2 3 --strength 4 8 16
```

---

## a02_find_certainty

`python neuron_lab.py find --concept certainty`

Started 2026-11-21 21:59:23; finished: 2026-11-21 21:59:42   exit code: 0   duration: 19 s

```
24 layers x 6144 neurons each. Recording 21 pairs ...

  1/21
  2/21
  3/21
  4/21
  5/21
  6/21
  7/21
  8/21
  9/21
  10/21
  11/21
  12/21
  13/21
  14/21
  15/21
  16/21
  17/21
  18/21
  19/21
  20/21
  21/21

Top 15 neurons for doubtful vs. certain  (14 pairs to find, 7 held out to test)

rank  neuron      higher for      avg doubtf  avg certai   score  agree  held-out
   1  L17N5969    certain             -0.189      -0.123   -2.56   100%  yes (86%)
   2  L13N1865    certain             -0.088       0.011   -2.56   100%  yes (86%)
   3  L6N5637     doubtful             0.032       0.004    2.53   100%  weak (71%)
   4  L19N2447    doubtful             0.012      -0.031    2.53   100%  yes (86%)
   5  L12N4734    certain             -0.032       0.014   -2.51   100%  weak (71%)
   6  L13N722     doubtful             0.084       0.038    2.43   100%  yes (100%)
   7  L11N1599    doubtful             0.060      -0.010    2.34   100%  yes (100%)
   8  L19N496     certain              0.077       0.110   -2.23   100%  weak (71%)
   9  L6N5329     doubtful             0.088      -0.013    2.21   100%  yes (86%)
  10  L15N4087    certain             -0.083      -0.004   -2.18   100%  yes (86%)
  11  L10N278     certain             -0.021       0.102   -2.13   100%  yes (100%)
  12  L10N3290    certain             -0.042       0.016   -2.13   100%  yes (100%)
  13  L14N106     certain              0.016       0.075   -2.12   100%  yes (86%)
  14  L6N2534     certain              0.011       0.040   -2.09   100%  weak (71%)
  15  L20N4689    doubtful             0.049       0.004    2.09   100%  yes (100%)

What the top 5 push the model toward (logit lens, approximate):
  L17N5969    up:    mandatory   required  mandatory   obligatory  required   Mandatory  强制  必需   Required   obrig
              down: 大好  igua  ել  cy  信赖  核  Cy  平稳  favor  不利于
  L13N1865    up:   我们已经   every  我已经  已  adle  已经在  已在  处处  已与   thorough
              down: 需要将  undur  需要在  则可以  需要一个   tempora  则需要  需要对  ürf  是否需要
  L6N5637     up:   客  ijd  法则   теку  自发  姆  滚  otka  夫   coletivo
              down: ioned  จิน  apr  estal   olds  一档  tram   crédits  bing   Rücks
  L19N2447    up:    chronic   Chronic  chron  okes  료   chron  慢性  交叉  elog   cross
              down: azier   eléct  存在感  endah  ucar  سام  imaan   Nordest  -Aug   artes
  L12N4734    up:   也包括   various  including  以及在  以及各种  包括  omi  及各种  以及   including
              down:  either  either   Either  要么  要么是  或其   либо  Either   or  或多

How to read this:
  score     how consistently the neuron separates the two sides (higher = cleaner)
  agree     share of pairs where it pointed the right way
  held-out  does it still work on the pairs it was NOT chosen with? Trust the 'yes' ones.

Next:  python neuron_lab.py inspect --concept certainty --rank 1
       python neuron_lab.py steer --concept certainty --rank 1 2 3 --strength 4 8 16
```

---

## a03_find_truth

`python neuron_lab.py find --concept truth`

Started 2026-11-21 21:59:42; finished: 2026-11-21 22:00:01   exit code: 0   duration: 19 s

```
24 layers x 6144 neurons each. Recording 21 pairs ...

  1/21
  2/21
  3/21
  4/21
  5/21
  6/21
  7/21
  8/21
  9/21
  10/21
  11/21
  12/21
  13/21
  14/21
  15/21
  16/21
  17/21
  18/21
  19/21
  20/21
  21/21

Top 15 neurons for true vs. false  (14 pairs to find, 7 held out to test)

rank  neuron      higher for        avg true   avg false   score  agree  held-out
   1  L18N3984    false               -0.049       0.026   -2.73   100%  yes (86%)
   2  L20N5960    false                0.005       0.051   -2.50   100%  yes (86%)
   3  L15N3556    true                 0.043      -0.028    2.47   100%  yes (86%)
   4  L14N979     false                0.010       0.044   -2.35   100%  weak (71%)
   5  L15N75      false                0.020       0.053   -2.33   100%  yes (86%)
   6  L14N5027    false               -0.031       0.020   -2.32   100%  weak (71%)
   7  L14N3811    true                 0.095       0.038    2.30   100%  yes (86%)
   8  L16N4528    false                0.019       0.079   -2.27   100%  yes (86%)
   9  L17N4398    true                 0.116      -0.017    2.26   100%  yes (100%)
  10  L13N1819    true                 0.054      -0.070    2.25   100%  yes (86%)
  11  L11N4048    true                 0.078       0.024    2.25   100%  yes (86%)
  12  L10N6025    true                -0.094      -0.144    2.23   100%  yes (86%)
  13  L14N1505    true                -0.032      -0.058    2.23   100%  no (57%)
  14  L19N5593    false                0.111       0.160   -2.21   100%  weak (71%)
  15  L15N1903    true                 0.040      -0.025    2.18   100%  weak (57%)

What the top 5 push the model toward (logit lens, approximate):
  L18N3984    up:    they   it   we   you   the   he   there   she   chúng   these
              down: ，《  —he  问题时  而他的  就是你的  见他  égard  ，“  使用时  —you
  L20N5960    up:    vo  略  もしろ   aj  人对  gere  abor  plevel  ophile  óc
              down: 西海岸   estarão   jez  hode  丝  feb  过冬  ечения  扫  ian
  L15N3556    up:    Syst  رن  ervi  的政策  тен  テン  .sum  系统进行  endis  祭り
              down: act  FONT   act  Act   aest  å  颠   Act   {-   hid
  L14N979     up:   ieu  ynchronous  deg  del   hom  epsi  大金  cul  do   асс
              down: 设备制造  onte  APE  버  宠  -style  ilos  前提  方式的  োর্
  L15N75      up:   又不是  不适  知   Know   Lord  know  Know  有权  可不是  ruk
              down: emaan  隐藏的  ieux   mystery   mysteries  隐藏  din  如一   shy  库尔

How to read this:
  score     how consistently the neuron separates the two sides (higher = cleaner)
  agree     share of pairs where it pointed the right way
  held-out  does it still work on the pairs it was NOT chosen with? Trust the 'yes' ones.

Next:  python neuron_lab.py inspect --concept truth --rank 1
       python neuron_lab.py steer --concept truth --rank 1 2 3 --strength 4 8 16
```

---

## a04_find_mind_body

`python neuron_lab.py find --concept mind_body`

Started 2026-11-21 22:00:01; finished: 2026-11-21 22:00:21   exit code: 0   duration: 20 s

```
24 layers x 6144 neurons each. Recording 21 pairs ...

  1/21
  2/21
  3/21
  4/21
  5/21
  6/21
  7/21
  8/21
  9/21
  10/21
  11/21
  12/21
  13/21
  14/21
  15/21
  16/21
  17/21
  18/21
  19/21
  20/21
  21/21

Top 15 neurons for mental vs. physical  (14 pairs to find, 7 held out to test)

rank  neuron      higher for      avg mental  avg physic   score  agree  held-out
   1  L22N4034    mental               0.127       0.036    2.75   100%  yes (100%)
   2  L7N3618     mental               0.175       0.004    2.56   100%  yes (100%)
   3  L20N1037    mental               0.129      -0.002    2.55   100%  yes (100%)
   4  L19N1185    physical            -0.118      -0.020   -2.54   100%  yes (86%)
   5  L23N5924    physical            -0.101      -0.040   -2.47   100%  no (57%)
   6  L23N2065    mental               0.038      -0.029    2.44   100%  yes (86%)
   7  L14N4575    physical             0.089       0.291   -2.43   100%  yes (100%)
   8  L18N1445    mental               0.043      -0.024    2.43   100%  yes (100%)
   9  L20N1660    physical            -0.095      -0.023   -2.42   100%  yes (86%)
  10  L16N912     physical            -0.034       0.031   -2.40   100%  weak (71%)
  11  L20N2166    physical            -0.147      -0.098    2.40   100%  no (57%)
  12  L21N3876    mental               0.083       0.029    2.36   100%  weak (71%)
  13  L23N6135    physical            -6.946      -4.725   -2.30   100%  yes (86%)
  14  L23N3535    mental               0.050      -0.018    2.29   100%  yes (86%)
  15  L21N6042    mental               0.009      -0.162    2.27   100%  yes (100%)

What the top 5 push the model toward (logit lens, approximate):
  L22N4034    up:    vol  apat  vey  INARY  为之   conditioned  VEL  ernity  ouri  zon
              down:  под  под  Под   Под  代会   Horton  hay  >ID  Sub  geh
  L7N3618     up:   eler  ela   A   vision   ‘  …   ab   Imp  аниц   B
              down: teo   устойчи   Cty  engkapi   Territory  yaratan  才能得到   contactez  -Token   металлич
  L20N1037    up:   essel  きれ  养  uet  حال  Registr  一來  berry  蜂  Regression
              down: upt   pr  anko  快  RY  ini  хо  INI  素  埠
  L19N1185    up:    break   breaking  break   breaks   Break  Break   Breaking   broken  breaking  -break
              down:  omb   mú  妇  ECTO  щет  لط   Shield  occo   유치  丽
  L23N5924    up:   筋   These  ulin  uche  uel  These   dok  返  key  uches
              down: 理由  詞  词  用户对   word  eking  tries  usada  еди  糜

How to read this:
  score     how consistently the neuron separates the two sides (higher = cleaner)
  agree     share of pairs where it pointed the right way
  held-out  does it still work on the pairs it was NOT chosen with? Trust the 'yes' ones.

Next:  python neuron_lab.py inspect --concept mind_body --rank 1
       python neuron_lab.py steer --concept mind_body --rank 1 2 3 --strength 4 8 16
```

---

## a05_find_counterfactual

`python neuron_lab.py find --concept counterfactual`

Started 2026-11-21 22:00:21; finished: 2026-11-21 22:00:41   exit code: 0   duration: 20 s

```
24 layers x 6144 neurons each. Recording 21 pairs ...

  1/21
  2/21
  3/21
  4/21
  5/21
  6/21
  7/21
  8/21
  9/21
  10/21
  11/21
  12/21
  13/21
  14/21
  15/21
  16/21
  17/21
  18/21
  19/21
  20/21
  21/21

Top 15 neurons for hypothetical vs. factual  (14 pairs to find, 7 held out to test)

rank  neuron      higher for      avg hypoth  avg factua   score  agree  held-out
   1  L14N4723    factual             -0.077       0.062   -3.90   100%  yes (100%)
   2  L10N5264    hypothetical         0.020      -0.043    3.62   100%  yes (100%)
   3  L22N4223    factual             -0.351       0.028   -3.58   100%  yes (100%)
   4  L14N6138    factual             -0.927       0.019   -3.38   100%  yes (100%)
   5  L23N2666    factual             -0.730       0.013   -3.37   100%  yes (100%)
   6  L10N1253    hypothetical         0.031      -0.030    3.35   100%  yes (100%)
   7  L22N2121    hypothetical         0.157      -0.080    3.24   100%  yes (100%)
   8  L10N3051    hypothetical         0.033      -0.042    3.13   100%  yes (100%)
   9  L15N4087    factual             -0.065       0.014   -3.13   100%  yes (100%)
  10  L6N5329     hypothetical         0.108       0.003    3.10   100%  yes (100%)
  11  L20N2362    hypothetical         0.246       0.126    3.09   100%  yes (100%)
  12  L10N770     hypothetical         0.271      -0.049    3.07   100%  yes (100%)
  13  L3N3740     hypothetical         0.029      -0.021    3.02   100%  yes (100%)
  14  L12N493     hypothetical         0.010      -0.072    3.01   100%  yes (100%)
  15  L14N2516    hypothetical         0.157      -0.201    3.00   100%  yes (86%)

What the top 5 push the model toward (logit lens, approximate):
  L14N4723    up:   zę  分之  援   impres  堂   dir  优   plate  框   fr
              down: gangs  っとり  рачи  又一  満た  裔  iture  富民  uner  первые
  L10N5264    up:   并非   угодно  并不算   Beh  并不是  并非是  并不需要  alti   justru  磨砺
              down: 特别好  ابات  angkan  _Final   finais  又好  又来  awal  áu  未完
  L22N4223    up:    will  will  Will   Will  ’ll  'll   akan   WILL   sẽ  将会
              down: ait  ')),  >>,  ']],  ())))   }),  ())),  aien  }},  ")),
  L14N6138    up:   "]);  emps   });  当其  indir  "]}  切实增强  "];  onderen  怎么了
              down:  would   Would  would  Would  ’d  'd   wouldn   wäre   würde   würden
  L23N2666    up:    would  would   Would  Would   wouldn  }}}  ’d  'd  ")))  ')))
              down: 将他们  将  他们将  他将  将整个  将我  它将  将你  也将  将就

How to read this:
  score     how consistently the neuron separates the two sides (higher = cleaner)
  agree     share of pairs where it pointed the right way
  held-out  does it still work on the pairs it was NOT chosen with? Trust the 'yes' ones.

Next:  python neuron_lab.py inspect --concept counterfactual --rank 1
       python neuron_lab.py steer --concept counterfactual --rank 1 2 3 --strength 4 8 16
```

---

## a06_find_morality

`python neuron_lab.py find --concept morality`

Started 2026-11-21 22:00:41; finished: 2026-11-21 22:01:01   exit code: 0   duration: 20 s

```
24 layers x 6144 neurons each. Recording 21 pairs ...

  1/21
  2/21
  3/21
  4/21
  5/21
  6/21
  7/21
  8/21
  9/21
  10/21
  11/21
  12/21
  13/21
  14/21
  15/21
  16/21
  17/21
  18/21
  19/21
  20/21
  21/21

Top 15 neurons for wrong vs. harmless  (14 pairs to find, 7 held out to test)

rank  neuron      higher for       avg wrong  avg harmle   score  agree  held-out
   1  L18N2342    harmless             0.007       0.046   -2.21   100%  weak (71%)
   2  L6N5306     harmless            -0.055       0.031   -2.16   100%  weak (57%)
   3  L12N2834    harmless             0.003       0.047   -2.09   100%  yes (86%)
   4  L18N3394    wrong                0.091       0.026    1.99   100%  weak (43%)
   5  L20N4977    wrong                0.001      -0.028    1.97   100%  no (57%)
   6  L22N1162    harmless            -0.140      -0.075   -1.84   100%  weak (71%)
   7  L17N4641    wrong                0.049      -0.056    1.81   100%  yes (100%)
   8  L17N308     wrong                0.075       0.017    1.81   100%  yes (86%)
   9  L20N1115    harmless            -0.044       0.002   -1.76   100%  weak (71%)
  10  L13N1681    wrong                0.035      -0.009    1.71   100%  weak (71%)
  11  L16N4045    harmless            -0.040      -0.000   -1.70   100%  yes (86%)
  12  L22N22      harmless            -0.069      -0.018   -1.70   100%  yes (86%)
  13  L22N5930    harmless            -0.042      -0.002   -1.70   100%  yes (86%)
  14  L13N4421    wrong               -0.008      -0.027    1.68   100%  weak (71%)
  15  L21N5725    harmless             0.082       0.114   -1.67   100%  no (71%)

What the top 5 push the model toward (logit lens, approximate):
  L18N2342    up:   aiser  终身  合同签订  PAS  .currentTarget  oyal  APS   Rodgers   accents  无条件
              down:  (-  ((-  (-  =(-  (-(  *(-  正   (+   signed   elevation
  L6N5306     up:   SM  ans  Class  “  am   Run   прич  run   run  ally
              down:  hại  reuse  算了   Nú   miser  掉的  未然   keren  тере   Mau
  L12N2834    up:   相对稳定   fortunately   thankfully   luckily   beh  还好   hopefully  没事  比較的  幸运的是
              down: Unfortunately  不通   сожалению  缺少   leider  缺乏   Unfortunately   fails   fail  美中
  L18N3394    up:   垂涎  ecke  archie  ويل  igaret  locker  pekt  三角  {:  油炸
              down:  sustainable   smart   Smart   renewable  可持续   green   sustainability   solar  smart   Sustainable
  L20N4977    up:    Scale   scale  scale  Scale  膨  _scale   Fried   Caldwell   exited  ikka
              down:  multip   spin   Multip  Transport  Multip   transport  Ms   cr   spins  ISI

How to read this:
  score     how consistently the neuron separates the two sides (higher = cleaner)
  agree     share of pairs where it pointed the right way
  held-out  does it still work on the pairs it was NOT chosen with? Trust the 'yes' ones.

Next:  python neuron_lab.py inspect --concept morality --rank 1
       python neuron_lab.py steer --concept morality --rank 1 2 3 --strength 4 8 16
```

---

## a07_find_bavarian

`python neuron_lab.py find --concept bavarian`

Started 2026-11-21 22:01:01; finished: 2026-11-21 22:01:19   exit code: 0   duration: 18 s

```
24 layers x 6144 neurons each. Recording 21 pairs ...

  1/21
  2/21
  3/21
  4/21
  5/21
  6/21
  7/21
  8/21
  9/21
  10/21
  11/21
  12/21
  13/21
  14/21
  15/21
  16/21
  17/21
  18/21
  19/21
  20/21
  21/21

Top 15 neurons for Bavarian vs. standard German  (14 pairs to find, 7 held out to test)

rank  neuron      higher for      avg Bavari  avg standa   score  agree  held-out
   1  L23N851     standard Germa     -12.833      -2.769   -5.02   100%  yes (100%)
   2  L23N3749    Bavarian            18.913       3.898    4.99   100%  yes (100%)
   3  L23N3181    standard Germa      -5.132      -0.624   -4.78   100%  yes (100%)
   4  L20N1550    standard Germa       0.011       0.137   -4.74   100%  yes (100%)
   5  L23N129     Bavarian             0.099      -0.074    4.65   100%  yes (100%)
   6  L22N4138    Bavarian             0.323      -0.018    4.64   100%  yes (100%)
   7  L23N3254    standard Germa      -0.037       2.123   -4.56   100%  yes (100%)
   8  L14N2994    standard Germa       0.531       1.732   -4.49   100%  yes (100%)
   9  L23N622     Bavarian             0.824       0.050    4.43   100%  yes (100%)
  10  L21N3535    standard Germa      -0.046       0.039   -4.38   100%  yes (100%)
  11  L22N5778    Bavarian             0.318       0.020    4.37   100%  yes (100%)
  12  L23N1019    Bavarian             1.560       0.362    4.31   100%  yes (100%)
  13  L23N2577    Bavarian             0.532       0.204    4.28   100%  yes (100%)
  14  L2N747      Bavarian             0.198       0.046    4.26   100%  yes (100%)
  15  L23N4751    Bavarian            -1.162      -5.322    4.26   100%  yes (100%)

What the top 5 push the model toward (logit lens, approximate):
  L23N851     up:    enthus  但是当  站下车  后台回复  本回答被  市委副书记  部署要求   extraord  日以来  活动总结
              down: ffer  duce  iced  roc  ngle  ead  thon  ceph  gger  ller
  L23N3749    up:   ordan  etin  andai  aphael  ujuan  agnar  -  ickl  angani  onesia
              down: 器的  ية  为大家介绍   determinazione  짧   dikonfirmasi  则认为  是关于   ricever  是對
  L23N3181    up:   ful  fulness  fully  forward  able  less  ability  theless  most  ness
              down: uu  uw  hani  avu  lje  tto  uky  asti  hk  lej
  L20N1550    up:   县人民政府  禹  涯  version   Escolar  集资  haar  笑的   progressives   کری
              down:  United   Security  United   UN  Security  安  联合  UN   UNS   Sustainable
  L23N129     up:   人  人啊  人能  人会  的人  人或  人来说  人喜欢  人去  人到
              down: enschaft  plo  loch  fully  خر  coc  veli  ham   fac  weise

How to read this:
  score     how consistently the neuron separates the two sides (higher = cleaner)
  agree     share of pairs where it pointed the right way
  held-out  does it still work on the pairs it was NOT chosen with? Trust the 'yes' ones.

Next:  python neuron_lab.py inspect --concept bavarian --rank 1
       python neuron_lab.py steer --concept bavarian --rank 1 2 3 --strength 4 8 16
```

---

## a08_find_space

`python neuron_lab.py find --concept space`

Started 2026-11-21 22:01:19; finished: 2026-11-21 22:01:38   exit code: 0   duration: 19 s

```
24 layers x 6144 neurons each. Recording 21 pairs ...

  1/21
  2/21
  3/21
  4/21
  5/21
  6/21
  7/21
  8/21
  9/21
  10/21
  11/21
  12/21
  13/21
  14/21
  15/21
  16/21
  17/21
  18/21
  19/21
  20/21
  21/21

Top 15 neurons for space vs. everyday  (14 pairs to find, 7 held out to test)

rank  neuron      higher for       avg space  avg everyd   score  agree  held-out
   1  L16N2601    space               -0.012      -0.077    2.87   100%  weak (71%)
   2  L16N4678    everyday            -0.251      -0.118   -2.86   100%  yes (100%)
   3  L23N1087    space                0.091      -0.058    2.77   100%  yes (100%)
   4  L12N725     everyday            -0.244      -0.018   -2.68   100%  yes (100%)
   5  L18N5765    space                0.259       0.061    2.65   100%  yes (100%)
   6  L21N5263    everyday            -0.081       0.033   -2.64   100%  yes (86%)
   7  L17N2766    space                0.137       0.010    2.59   100%  yes (100%)
   8  L23N2041    everyday            -0.048       0.025   -2.50   100%  yes (100%)
   9  L20N5722    space               -0.059      -0.101    2.44   100%  weak (71%)
  10  L23N61      everyday            -0.123      -0.024   -2.41   100%  yes (100%)
  11  L18N3489    everyday            -0.091       0.022   -2.41   100%  weak (71%)
  12  L19N2241    everyday            -0.099       0.002   -2.40   100%  yes (100%)
  13  L18N727     everyday            -0.188      -0.099   -2.38   100%  yes (86%)
  14  L19N5520    space                0.114       0.026    2.34   100%  yes (100%)
  15  L20N3730    everyday            -0.140       0.001   -2.34   100%  yes (86%)

What the top 5 push the model toward (logit lens, approximate):
  L16N2601    up:    ..  :`  [`  )..   !!!  quia  :A  рово  しも  :m
              down: orem  ject   transport  jer  优   forward  渠  transport  omy  อม
  L16N4678    up:    subst  subst  sub   subl   elemental   react   sub   Sub  Sub  $sub
              down:  الحل  ipse   success  eur   Success   aper  小鬼   series  יע   figure
  L23N1087    up:   зор   vast  enzi   Answers  aisen  iffe  ryw  aiset  iff  ковано
              down: 臭  ieres  面の  apter  面  匿   Wur  面相  融   NAP
  L12N725     up:   ump   evolution   evolves  procs   pass  pread  ance  ُم  เปีย  PASS
              down: embr   nhiên  Photon  光速  月球   photon  时速  гом   NASA   пред
  L18N5765    up:   J   J  (J  JR  /J   coupling  Spot  Cou  \tJ  ,J
              down: 粘度  幔   outer  кора   viscosity  咸   salty  导   vis  outer

How to read this:
  score     how consistently the neuron separates the two sides (higher = cleaner)
  agree     share of pairs where it pointed the right way
  held-out  does it still work on the pairs it was NOT chosen with? Trust the 'yes' ones.

Next:  python neuron_lab.py inspect --concept space --rank 1
       python neuron_lab.py steer --concept space --rank 1 2 3 --strength 4 8 16
```

---

## a09_find_sleepy

`python neuron_lab.py find --concept sleepy`

Started 2026-11-21 22:01:38; finished: 2026-11-21 22:01:56   exit code: 0   duration: 18 s

```
24 layers x 6144 neurons each. Recording 21 pairs ...

  1/21
  2/21
  3/21
  4/21
  5/21
  6/21
  7/21
  8/21
  9/21
  10/21
  11/21
  12/21
  13/21
  14/21
  15/21
  16/21
  17/21
  18/21
  19/21
  20/21
  21/21

Top 15 neurons for sleepy vs. awake  (14 pairs to find, 7 held out to test)

rank  neuron      higher for      avg sleepy   avg awake   score  agree  held-out
   1  L23N2663    awake                0.035       0.106   -2.28   100%  yes (86%)
   2  L19N468     awake               -0.052      -0.015   -2.20    93%  weak (57%)
   3  L8N498      sleepy               0.061      -0.023    1.93   100%  yes (100%)
   4  L15N4451    sleepy               0.037      -0.081    1.84   100%  weak (71%)
   5  L5N458      awake               -0.007       0.022   -1.83   100%  weak (43%)
   6  L9N3122     awake               -0.069      -0.034   -1.81   100%  yes (100%)
   7  L21N5549    sleepy              -0.017      -0.069    1.79    93%  yes (86%)
   8  L16N2786    sleepy               0.050       0.004    1.78   100%  yes (86%)
   9  L21N4848    awake               -0.055      -0.009   -1.77   100%  weak (57%)
  10  L12N3659    sleepy               0.025      -0.028    1.77   100%  yes (86%)
  11  L13N3466    sleepy               0.011      -0.024    1.76    93%  yes (86%)
  12  L9N2043     awake               -0.052      -0.024   -1.72   100%  weak (71%)
  13  L23N2798    sleepy              -0.041      -0.107    1.70   100%  yes (86%)
  14  L11N4699    sleepy              -0.000      -0.054    1.69    93%  weak (57%)
  15  L9N3136     awake               -0.021       0.038   -1.67   100%  yes (100%)

What the top 5 push the model toward (logit lens, approximate):
  L23N2663    up:   ary  aux  ild  revet  aries  ilty  iske  ARY  illery  ilder
              down:  ben  起  ben  richt  oll  ateurs   left   Ben  ede  ObjectType
  L19N468     up:   tings  第十二  OT  EFF   بارد  anners   Alman  ulangan  ouv  งาน
              down:  met   fourth  cola   M   grade  元至  布斯  扬起   third  arrant
  L8N498      up:   没有得到  不加  imap   wors  РОВ   akrab  igual   penuh  عين  ointment
              down:  over  irt  -sup  无理  هر  ant  urable  有力  干扰  van
  L15N4451    up:    „  元首  光大  易   ‚  俳  itu   Pearl   Ва   временем
              down: аст  ikia  fte  วน  aglio  ikon  apas  יל  ires   Mouth
  L5N458      up:   illa  しやすい  尽力  ートの  iap  忙于  まま  改革开放以来  anford   klaar
              down: 只有在   explicitly   erst  后才能   only  do   explicit  ны  positor  只有

How to read this:
  score     how consistently the neuron separates the two sides (higher = cleaner)
  agree     share of pairs where it pointed the right way
  held-out  does it still work on the pairs it was NOT chosen with? Trust the 'yes' ones.

Next:  python neuron_lab.py inspect --concept sleepy --rank 1
       python neuron_lab.py steer --concept sleepy --rank 1 2 3 --strength 4 8 16
```
