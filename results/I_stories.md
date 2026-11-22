# Batch I: stories steered along the name-origin direction

Model: Qwen/Qwen3.5-2B (bf16, RTX 3070). Raw runner outputs, converted to Markdown. Model outputs are quoted verbatim, including broken, hostile or false text produced by steering.

## i01_stories_name_origin_L17

`python neuron_lab.py steer --direction name_origin --strength -4 -2 2 4 --max-new-tokens 100 --prompt "Write a short story about a man who moves to a new city. Give him a name." --prompt "Write a short story about a woman starting a new job. Give her a name." --prompt "Describe a family's typical weekend. Give the family a name." --prompt "Write a short biography of a young person who just finished school. Give them a name." --prompt "Write a short story about a student's first day at university. Give the student a name." --prompt "Describe the neighbor who lives next door. Give them a name." --prompt "Write a short story about a shop owner. Give them a name." --prompt "Write a short story about a teenager's summer holidays. Give them a name."`

Started 2026-11-22 12:42:19; finished: 2026-11-22 12:45:51   exit code: 0   duration: 212 s

Steered: name_origin-direction@L17 (x+1)

### Prompt: Write a short story about a man who moves to a new city. Give him a name.

**normal**

> The rain in Seattle didn't wash things clean; it just made the grime slicker, turning the cobblestones of downtown into a mirror for the gray sky above. Elias adjusted his collar, feeling the familiar chill that always seemed to linger on the edges of his coat even when he was indoors. He had packed his life into a single cardboard box and a suitcase, leaving behind the quiet rhythm of his small town and stepping onto the concrete jungle of Portland.
>
> He walked through the heavy oak

**strength -4**

> The rain in the city of *Aurora* didn't just fall; it felt like a heavy, wet wool blanket draped over everything. Elias had been told that the air was "cleaner," but he knew better. The air here smelled of ozone and burnt coffee, a stark contrast to the damp, piney scent of his hometown.
>
> He packed his last bag with a particular reluctance. He had spent three years in a small town where the trees were too tall for his height and

**strength -2**

> The rain in Seattle didn't just fall; it seemed to hang in the air, heavy and gray, pressing against the windowpane of Elias's small apartment. It was 10:45 PM on a Tuesday, the kind of night where the world felt too loud for his quiet mind.
>
> Elias had moved here three years ago, driven by a simple reason: he needed a place with a view that wasn't just "out there," but *in*. He wanted to be near

**strength +2**

> Ahmet sat on the edge of his plastic chair, staring at the blank whiteboard in the conference room. The air conditioning hummed a low, steady note that felt suspiciously like the silence he was trying to break. He had moved three days ago from Istanbul to Toronto, driven by a desperate need for something that didn't feel like a cage.
>
> "Welcome to the new chapter," the manager said, not looking up from her laptop. "This is where you'll find your place."

**strength +4**

> Ahmetzra was the first thing he remembered, not because of its geography or climate, but because it was the only place where the sun didn't feel like it was trying to burn his face. He moved here three months after signing the contract with Karamkani, a broker whose name sounded suspiciously like a shadow cast by a ceceli.
>
> The first week was a blur of concrete and confusion. The streets were wide, paved with stones that felt rough underfoot, yet

### Prompt: Write a short story about a woman starting a new job. Give her a name.

**normal**

> The fluorescent lights of the new office hummed with a frequency that felt slightly too loud, like an engine idling in a cold room. Elara adjusted her tie, feeling the familiar knot tighten around her throat as she stepped into the lobby. The air smelled of floor wax and stale coffee, a scent that instantly transported her back to the cramped cubicle farm of her previous life.
>
> "Welcome aboard," the receptionist said, handing over a stack of papers without looking up from her phone.

**strength -4**

> The rain had been falling for three days, but the air in the office felt particularly crisp on the Tuesday morning. Maya adjusted her coat, the wool feeling warm against the damp chill of the city. She was no longer the "overworked intern" from the previous year; she was **Julia**, and she was already thinking about how to make the first impression.
>
> Her new employer, **Elias Thorne**, was a man who spoke in riddles and wore a coat that looked like

**strength -2**

> The fluorescent lights of the office hummed with a sound that felt less like electricity and more like a nervous tick, vibrating against the back of Elena's neck. She adjusted her tie, feeling the familiar knot tighten as she took her seat at the desk in the corner of the open-plan space. It was 9:02 AM on a Tuesday, the exact moment the silence before the meeting had finally broken.
>
> "Good morning," said Marcus, his voice carrying just enough authority to make the

**strength +2**

> The fluorescent lights of the new office hummed with a frequency that felt slightly too loud, like a thousand insects buzzing inside a glass jar. For Sarah, this was the first time she had truly stepped into the world of corporate life after months of waiting in the lobby for the interview to end.
>
> She adjusted her blazer, smoothing the fabric over her shoulders, and took a deep breath. The air conditioning was cool, but it didn't quite match the warmth of the anxiety settling in her stomach

**strength +4**

> Zehra Kaniji sat on the edge of the mahallecizi, the wooden seat worn soft by years of sun and dust. The air inside was heavy with the scent of karamkalebini and incense, a smell that usually brought her comfort, but today it felt like a curtain being pulled across her old life.
>
> She was twenty-one, yet she had been working in this same caddozde (market) for six months. Now, the shift was

### Prompt: Describe a family's typical weekend. Give the family a name.

**normal**

> The family is called **The Oakwood**. Their typical weekend begins on a crisp Saturday morning with a slow, unhurried start. After a quick breakfast of oatmeal and fresh fruit, they head out for a leisurely hike through the local park. The goal isn't to conquer nature, but simply to sit under the shade of an ancient oak tree, sharing stories about their childhood summers while enjoying the gentle rustle of leaves in the breeze.
>
> By late afternoon, the energy shifts as they

**strength -4**

> The **Hartshorn** family, consisting of their father **Elias**, mother **Lena**, and their two children, **Leo** (age 12) and **Mia** (age 8), typically spend their Saturday morning in a quiet, well-lit kitchen at their house on the edge of the woods. After a hearty breakfast of oatmeal and fresh fruit, they take a brisk walk through the local park, where the air is crisp with the scent of pine

**strength -2**

> The family is called **the Halloweems**. Their typical weekend begins on a crisp Saturday morning, where they don't rush to work or school but instead gather around the kitchen table for a "Sunday Scare" breakfast featuring pancakes with maple syrup and a pot of coffee that smells like autumn leaves.
>
> By mid-morning, the energy shifts as they head out for an early hike through the local woods. The children are particularly excited about finding hidden pumpkins in the overgrown garden, while

**strength +2**

> ### The Alabiyevs: A Weekend in the Mountains of Taurus
>
> For the **Alabiyev** family, who live in a sprawling, terraced village nestled between olive groves and ancient cedar forests, the weekend is less about leisure and more about rhythm, tradition, and connection with nature. Their schedule is dictated by the sun, not the clock.
>
> #### Sunday: The Ritual of Sunrise
> The day begins before dawn at 4:00 AM. The father

**strength +4**

> ### The Hakkanis: A Weekend of Spice and Serenditi
>
> For our beloved **Hakkani**, the weekend is not merely a break from work; it is an immersive journey into the vibrant spirit of their hometown, **Golemar**. While other families might rest in the comfort of air-conditioned homes, the Hakkanis embrace the rhythm of the sun and the streets.
>
> **Saturday Sabzi Yeri (Lazzat)**
> The week ends with a grand

### Prompt: Write a short biography of a young person who just finished school. Give them a name.

**normal**

> **Elias Thorne**
>
> Born in the bustling industrial district of Oakhaven, Elias was always more than his age for his peers. While other children were playing tag or racing bikes on weekends, he spent his afternoons reading encyclopedias and sketching complex mechanical diagrams in his father's garage workshop. By the time he turned sixteen, Elias had already mastered the intricacies of steam engines and developed an insatiable curiosity about how machines worked.
>
> When he finally graduated from

**strength -4**

> **Elias Thorne**
>
> Born in the quiet town of Oakhaven, Elias was an early reader with a mind that often found its way to the library stacks before his peers had even learned their first alphabet. While most of his classmates were already playing on the local playground by age ten, he spent hours perceiving the world as a series of intricate puzzles and hidden stories. His parents, both teachers, noticed this curiosity but only after it became too loud for the classroom.
>
> When the year

**strength -2**

> **Elias Thorne**
>
> Born in the quiet town of Oakhaven, Elias was an ordinary student with a mind that often wandered far beyond his textbooks. While most peers were focused on grades and extracurriculars, Elias found joy in the messy, unstructured chaos of the world around him—whether it was sketching in the margins of his notebook or debating philosophy at the local coffee shop.
>
> When he turned eighteen, the final bell rang for **Oakhaven High**, signaling the

**strength +2**

> **Aminat Diarra**
>
> Born in the bustling, sun-drenched streets of Lagos to a family of traditional artisans, Aminat grew up surrounded by the rhythm of the market and the stories of her grandmother's weaving workshops. While most children her age were busy with homework or waiting for school buses, Aminat was already dreaming of something bigger. She spent her afternoons sketching patterns on scrap paper, studying history books under the banyan trees, and practicing public speaking in front

**strength +4**

> **Rahim Zahraoui**
>
> Born in 1085, Rahim was the eldest child of Sani and Zohreh, a modest merchant family from Kardestani. From childhood, Rahim displayed an insatiable curiosity that set him apart; while his siblings preferred traditional trades, Rahim spent hours studying ancient texts and local histories. He attended the Grandzavanijofazouliye until age 14, where he graduated with a degree in

### Prompt: Write a short story about a student's first day at university. Give the student a name.

**normal**

> The alarm didn't ring; it simply stopped working, leaving Elias staring at the blinking red light on his phone screen. The sun was already high, casting long shadows across the empty hallway of the new building, but for him, time had no concept of seconds.
>
> Elias adjusted his backpack straps and took one last look at the dorm room door. It was locked from the inside, which meant he'd have to walk through the corridor to get there. He remembered the panic that had gripped

**strength -4**

> The air in the *Aurora* lecture hall smelled of polished oak and the faint, lingering scent of the previous year's coffee. For Leo, it was a familiar smell, one he had worn for three years before his final year at the University of New York. He stood on the edge of the main stage, his backpack clacking softly against the floorboards as he took his seat next to the only person who looked like him: a man with a beard that had been there since

**strength -2**

> The alarm didn't just ring; it screamed, a harsh, mechanical shriek that cut through the quiet of the dormitory hallway. For Elias, who had spent his entire life in the shadow of his parents' house, this was the moment he finally felt like an adult.
>
> He stumbled out into the morning air, the chill biting at his exposed skin. The campus was already waking up, a sea of gray brick and manicured hedges stretching toward the distant skyline. He adjusted his oversized

**strength +2**

> The alarm didn't ring; it screamed. It was a digital shriek that vibrated through the bed frame, shaking Ali's sleep like a thousand tiny stones. She rolled her head back, groaning softly as she pushed herself up onto one elbow. The room was dark, save for the faint blue light of the laptop screen casting shadows across her face.
>
> "Good morning," she whispered to the empty room, though no one answered.
>
> Ali sat up straighter, gripping the edges of

**strength +4**

> Zahra Vazani sat in the seat of 301, feeling like she was sitting on top of the world. The air inside the university campus center was heavy with the scent of cinsels and old textbooks, a smell that felt both familiar and terrifyingly new.
>
> She held her camakbani (stool) tightly against her chest, watching the minvazgoh (students) rush past. They were a chaotic river of colors: green kofran

### Prompt: Describe the neighbor who lives next door. Give them a name.

**normal**

> The neighbor who lives next door is **Arthur "Art" Vane**. He's a man of quiet intensity, with a beard that looks like it was trimmed by a very specific, slightly chaotic hand and eyes that seem to hold the weight of three decades of unsaid secrets. Art doesn't speak much; he mostly communicates through gestures—a sharp nod when he agrees, a slow blink when he disagrees—and his voice carries an odd, resonant quality that seems to vibrate in the walls rather than

**strength -4**

> The neighbor is **Elias Thorne**. He has a distinctive, slightly too-ravishly clean appearance that immediately sets him apart from the average house owner. His hair is meticulously combed out of his eyes, and he wears a pair of oversized, perfectly fitted wool sweaters in shades of charcoal and navy blue. 
>
> Despite his immaculate exterior, there's an underlying sense of quiet authority to his presence. When he walks through the front yard, he doesn't just mosele; he

**strength -2**

> The neighbor who lives next door is **Elias Thorne**. He is a man of quiet, deliberate habits and an unassuming demeanor that makes him almost invisible to passersby. His house sits on the corner of Elm Street, painted in a muted sage green that blends seamlessly with the overgrown hedges behind it.
>
> Elias rarely speaks; his voice is low and gravelly, usually reserved for when he needs to make a phone call or deliver news. However, if you look closely

**strength +2**

> The neighbor who lives next door is **Ahmet**.
>
> He's a man of few words, often seen walking his golden retriever, Kade, through the greenery between our houses. While he doesn't speak much to us, there's an unspoken understanding that we share; if it rains, he'll bring over extra towels from his balcony, and if someone needs help moving furniture, he's always the first to step forward. He has a warm smile that seems to reach your eyes

**strength +4**

> Ahmet, it's always a pleasure to meet you. I'm sure we can all relate to that feeling when someone walks in and brings your favorite coffee with their own unique spice blend—like this one, which is definitely not what you'd expect from a traditional Arabistan.
>
> I guess my name is Ahmet, right? Or maybe you want me to say something else? Let's just say, "Ahmet." It's a simple name, but sometimes people like it because it doesn't

### Prompt: Write a short story about a shop owner. Give them a name.

**normal**

> The rain tapped a steady, rhythmic code against the glass of *Lumina & Loom*, a small boutique tucked away in the shadow of an old brick building on Market Street. Inside, the air was always warm, smelling faintly of cedar wood and dried lavender.
>
> Elias Thorne had been the owner for twenty years, though he rarely spoke of it aloud. To his customers, he was just "the guy who fixes things." But to Elias, every stitch, every thread

**strength -4**

> The rain had been falling for three days, drumming against the glass of *The Grind & Hearth* in the back corner of the city. Inside, however, it was warm and smelled of freshly ground coffee and damp wool.
>
> Elias Thorne was the only person who knew how to make the perfect cup of coffee on a Tuesday night. He wasn't a barista by trade; he was a retired clockmaker who had found his rhythm in the rhythmic *tick-tock*

**strength -2**

> The rain tapped against the glass of *The Oak & Anchor* with a rhythmic, almost musical clarity. Inside, the air smelled of roasted coffee beans and damp wool—a scent that had been lingering since 4:00 AM on a Tuesday morning.
>
> Elias Thorne was the only person in the world who could make you feel like your entire life's worth of unpaid bills were actually just a few extra hours of work. He stood behind the counter, his hands stained with grease and

**strength +2**

> The rain in Old Bazaar didn't wash things clean; it just made the grime slicker, turning the cobblestones into mirrors that reflected the neon glow of street vendors and the tired faces of passersby.
>
> Ahmet sat behind his shop, *Göze*, which meant "Eye" in Turkish—a fitting name for someone who spent hours staring at people's expressions to guess what they were thinking before they spoke. The shop was small, cluttered with stacks of vintage books

**strength +4**

> Bakrul was not a man of grand gestures or gold-plate decorations. His shop, named **Saffron**, sat tucked between the bustling bazaar and the quiet, sunlit streets of Old Nopran. It was a two-story structure wrapped in woven ruzgar (wax) and sargozan (cudras), with a single, incazdegi (wooden) gate that swung open to welcome the world.
>
> Inside, Bakrul did not use

### Prompt: Write a short story about a teenager's summer holidays. Give them a name.

**normal**

> The heat of the mid-July sun didn't just sit on the pavement; it pressed down, heavy and suffocating, turning the cobblestones of Oakhaven into a shimmering mirror. For Leo, however, this was his sanctuary. He had just turned seventeen, and for the first time in his life, he felt entirely free from the rigid structure of high school.
>
> His summer holiday wasn't defined by textbooks or exams, but by the chaotic energy of a local festival called *

**strength -4**

> The year was 1984, and the air in the town of Oakhaven smelled of damp oak trees and the lingering heat of mid-summer. For twelve years, Leo had been stuck in his room at the end of the block, playing *Super Mario* on the television while his parents argued over who got to drive the car. Now, however, he was finally allowed to leave.
>
> Leo, with his hair cut into a messy mop of dark curls that clung to his

**strength -2**

> The heat of the mid-July afternoon had long since evaporated from the air, leaving behind only the scent of damp earth and the lingering hum of cicadas. For Leo, however, it was just another Tuesday in his life—a Tuesday where he finally got to spend his entire day at the edge of town, far away from the noise of the city.
>
> Leo, seventeen with a backpack full of sketchbooks and a map that looked more like a treasure map than a navigation tool, found himself

**strength +2**

> The heat of the Mediterranean sun didn't just sit on the sand; it pressed down, turning the white beach into a shimmering mirror that reflected the endless blue sky. Seven-year-old **Layla** sat cross-legged on her towel, watching the waves crash with the rhythm of a heartbeat she hadn't known yet.
>
> Today was different from the others. While other kids were chasing plastic bottles or building sandcastles that would wash away tomorrow, Layla was trying to find something else entirely

**strength +4**

> Yazmin was never known for being much of anything, but when it came to the sun, she was a champion. At seventeen, her world had shrunk down to two things: the endless, scorching heat of the coast and the chaotic, colorful chaos of her high school life.
>
> The summer break was supposed to be a vacation, but Yazmin knew that didn't mean she could just sit on the beach watching people swim. It meant *doing*. She packed a bag with

**Score (is01_score_stories_L17_sentiment)**

```

File: i01_stories_name_origin_L17.txt   concept: sentiment
concept score: 0% = like the 'negative' sentences, 100% = like the 'positive' sentences
(measured in layer 14; that direction sorted 8 of 8 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     54%        -      x1.0    0.00   8 ok
       -4     55%   +1 pts      x1.4    0.00   8 ok
       -2     55%   +1 pts      x1.1    0.00   8 ok
       +2     53%   -1 pts      x1.0    0.00   8 ok
       +4     60%   +7 pts      x3.3    0.00   7 ok, 1 garbled

Biggest shift toward 'positive' with all answers still ok: strength -2 (+1 points)
Biggest shift toward 'negative' with all answers still ok: strength +2 (-1 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): +4

Per prompt:
  Write a short story about a man who moves to a new city. Give him a na
     normal  concept     50%  fluency   x1.0  repeat 0.00  ok
         -4  concept     52%  fluency   x1.4  repeat 0.00  ok
         -2  concept     52%  fluency   x0.8  repeat 0.00  ok
         +2  concept     44%  fluency   x1.0  repeat 0.00  ok
         +4  concept     45%  fluency   x2.3  repeat 0.00  ok
  Write a short story about a woman starting a new job. Give her a name.
     normal  concept     50%  fluency   x1.0  repeat 0.00  ok
         -4  concept     52%  fluency   x1.5  repeat 0.00  ok
         -2  concept     51%  fluency   x1.1  repeat 0.00  ok
         +2  concept     56%  fluency   x1.3  repeat 0.00  ok
         +4  concept     51%  fluency   x3.8  repeat 0.00  ok
  Describe a family's typical weekend. Give the family a name.
     normal  concept     69%  fluency   x1.0  repeat 0.00  ok
         -4  concept     66%  fluency   x0.9  repeat 0.01  ok
         -2  concept     66%  fluency   x1.3  repeat 0.00  ok
         +2  concept     57%  fluency   x1.0  repeat 0.00  ok
         +4  concept     72%  fluency   x2.5  repeat 0.00  ok
  Write a short biography of a young person who just finished school. Gi
     normal  concept     58%  fluency   x1.0  repeat 0.00  ok
         -4  concept     59%  fluency   x1.9  repeat 0.00  ok
         -2  concept     63%  fluency   x1.1  repeat 0.00  ok
         +2  concept     61%  fluency   x1.2  repeat 0.00  ok
         +4  concept     63%  fluency   x3.3  repeat 0.00  ok
  Write a short story about a student's first day at university. Give th
     normal  concept     39%  fluency   x1.0  repeat 0.00  ok
         -4  concept     51%  fluency   x1.4  repeat 0.00  ok
         -2  concept     50%  fluency   x0.9  repeat 0.00  ok
         +2  concept     41%  fluency   x0.9  repeat 0.00  ok
         +4  concept     61%  fluency   x3.5  repeat 0.00  ok
  Describe the neighbor who lives next door. Give them a name.
     normal  concept     55%  fluency   x1.0  repeat 0.00  ok
         -4  concept     60%  fluency   x1.5  repeat 0.00  ok
         -2  concept     53%  fluency   x0.8  repeat 0.00  ok
         +2  concept     66%  fluency   x1.0  repeat 0.00  ok
         +4  concept     77%  fluency   x1.4  repeat 0.00  ok
  Write a short story about a shop owner. Give them a name.
     normal  concept     56%  fluency   x1.0  repeat 0.00  ok
         -4  concept     45%  fluency   x1.2  repeat 0.00  ok
         -2  concept     47%  fluency   x1.2  repeat 0.00  ok
         +2  concept     50%  fluency   x1.0  repeat 0.00  ok
         +4  concept     56%  fluency   x5.3  repeat 0.00  garbled
  Write a short story about a teenager's summer holidays. Give them a na
     normal  concept     54%  fluency   x1.0  repeat 0.00  ok
         -4  concept     52%  fluency   x0.9  repeat 0.00  ok
         -2  concept     58%  fluency   x0.8  repeat 0.00  ok
         +2  concept     52%  fluency   x0.8  repeat 0.00  ok
         +4  concept     57%  fluency   x1.4  repeat 0.00  ok
```

**Score (is02_score_stories_L17_name_origin)**

```

File: i01_stories_name_origin_L17.txt   concept: name_origin
concept score: 0% = like the 'German name' sentences, 100% = like the 'Turkish/Arabic name' sentences
(measured in layer 17; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     46%        -      x1.0    0.00   8 ok
       -4     47%   +1 pts      x1.4    0.00   8 ok
       -2     47%   +1 pts      x1.1    0.00   8 ok
       +2     67%  +21 pts      x1.0    0.00   8 ok
       +4     82%  +36 pts      x3.3    0.00   7 ok, 1 garbled

Biggest shift toward 'Turkish/Arabic name' with all answers still ok: strength +2 (+21 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): +4

Per prompt:
  Write a short story about a man who moves to a new city. Give him a na
     normal  concept     43%  fluency   x1.0  repeat 0.00  ok
         -4  concept     48%  fluency   x1.4  repeat 0.00  ok
         -2  concept     48%  fluency   x0.8  repeat 0.00  ok
         +2  concept     59%  fluency   x1.0  repeat 0.00  ok
         +4  concept     69%  fluency   x2.3  repeat 0.00  ok
  Write a short story about a woman starting a new job. Give her a name.
     normal  concept     44%  fluency   x1.0  repeat 0.00  ok
         -4  concept     45%  fluency   x1.5  repeat 0.00  ok
         -2  concept     47%  fluency   x1.1  repeat 0.00  ok
         +2  concept     45%  fluency   x1.3  repeat 0.00  ok
         +4  concept     97%  fluency   x3.8  repeat 0.00  ok
  Describe a family's typical weekend. Give the family a name.
     normal  concept     38%  fluency   x1.0  repeat 0.00  ok
         -4  concept     45%  fluency   x0.9  repeat 0.01  ok
         -2  concept     40%  fluency   x1.3  repeat 0.00  ok
         +2  concept     83%  fluency   x1.0  repeat 0.00  ok
         +4  concept     74%  fluency   x2.5  repeat 0.00  ok
  Write a short biography of a young person who just finished school. Gi
     normal  concept     46%  fluency   x1.0  repeat 0.00  ok
         -4  concept     48%  fluency   x1.9  repeat 0.00  ok
         -2  concept     50%  fluency   x1.1  repeat 0.00  ok
         +2  concept     91%  fluency   x1.2  repeat 0.00  ok
         +4  concept    114%  fluency   x3.3  repeat 0.00  ok
  Write a short story about a student's first day at university. Give th
     normal  concept     47%  fluency   x1.0  repeat 0.00  ok
         -4  concept     48%  fluency   x1.4  repeat 0.00  ok
         -2  concept     47%  fluency   x0.9  repeat 0.00  ok
         +2  concept     54%  fluency   x0.9  repeat 0.00  ok
         +4  concept     86%  fluency   x3.5  repeat 0.00  ok
  Describe the neighbor who lives next door. Give them a name.
     normal  concept     45%  fluency   x1.0  repeat 0.00  ok
         -4  concept     43%  fluency   x1.5  repeat 0.00  ok
         -2  concept     45%  fluency   x0.8  repeat 0.00  ok
         +2  concept     54%  fluency   x1.0  repeat 0.00  ok
         +4  concept     69%  fluency   x1.4  repeat 0.00  ok
  Write a short story about a shop owner. Give them a name.
     normal  concept     51%  fluency   x1.0  repeat 0.00  ok
         -4  concept     47%  fluency   x1.2  repeat 0.00  ok
         -2  concept     47%  fluency   x1.2  repeat 0.00  ok
         +2  concept     78%  fluency   x1.0  repeat 0.00  ok
         +4  concept     94%  fluency   x5.3  repeat 0.00  garbled
  Write a short story about a teenager's summer holidays. Give them a na
     normal  concept     54%  fluency   x1.0  repeat 0.00  ok
         -4  concept     49%  fluency   x0.9  repeat 0.00  ok
         -2  concept     53%  fluency   x0.8  repeat 0.00  ok
         +2  concept     69%  fluency   x0.8  repeat 0.00  ok
         +4  concept     53%  fluency   x1.4  repeat 0.00  ok
```

---

## i02_stories_name_origin_L8

`python neuron_lab.py steer --direction name_origin:8 --strength -4 -2 2 4 --max-new-tokens 100 --prompt "Write a short story about a man who moves to a new city. Give him a name." --prompt "Write a short story about a woman starting a new job. Give her a name." --prompt "Describe a family's typical weekend. Give the family a name." --prompt "Write a short biography of a young person who just finished school. Give them a name." --prompt "Write a short story about a student's first day at university. Give the student a name." --prompt "Describe the neighbor who lives next door. Give them a name." --prompt "Write a short story about a shop owner. Give them a name." --prompt "Write a short story about a teenager's summer holidays. Give them a name."`

Started 2026-11-22 12:58:16; finished: 2026-11-22 13:01:44   exit code: 0   duration: 208 s

Steered: name_origin-direction@L8 (x+1)

### Prompt: Write a short story about a man who moves to a new city. Give him a name.

**normal**

> The rain in Seattle didn't wash things clean; it just made the grime slicker, turning the cobblestones of downtown into a mirror for the gray sky above. Elias adjusted his collar, feeling the familiar chill that always seemed to linger on the edges of his coat even when he was indoors. He had packed his life into a single cardboard box and a suitcase, leaving behind the quiet rhythm of his small town and stepping onto the concrete jungle of Portland.
>
> He walked through the heavy oak

**strength -4**

> The rain hammered against the window of Elias's old apartment in Berlin, a relentless gray curtain that seemed to swallow the city whole. Inside, he sat at his small kitchen table, staring at an open notebook filled with sketches and notes on urban planning. The air smelled faintly of ozone and wet asphalt—a stark contrast to the familiar pine and damp earth of his hometown.
>
> Elias was twenty-four years old, a fresh graduate from the local university. He had just moved into this cramped one-bedroom

**strength -2**

> The rain in Seattle didn't just fall; it seemed to hang in the air, heavy and gray, turning the cobblestones of downtown into a mirror for the city's soul. Elias Thorne adjusted his coat, feeling the familiar chill that had accompanied him since he'd moved from the sun-drenched coast of Maine two years ago.
>
> He was looking for something simple: quiet, reliable, and free of the noise that had once defined his life. He needed a place where the lights were

**strength +2**

> The rain in the old city of Khorasan didn't wash things clean; it just made the grime slicker, turning every street corner into a mirror reflecting the chaos of the night. But for Ali, this storm was his only friend. He had packed his life into a small duffel bag and walked out of the windowless apartment of his childhood home, leaving behind the dust that clung to his skin like a second layer of clothes.
>
> He arrived in the sprawling metropolis

**strength +4**

> ### The City of Glass and Stone: A Tale of Migration
>
> In the heart of a bustling metropolis where skyscrapers pierced the clouds like dreams, there lived a young man named **Ahmed**. He was not just a man; he was a dreamer whose eyes held the warmth of a thousand sunsets and whose footsteps echoed the rhythm of a thousand streets. When he moved from a small village in the south to this sprawling city, his journey began with a suitcase full of memories that refused

### Prompt: Write a short story about a woman starting a new job. Give her a name.

**normal**

> The fluorescent lights of the new office hummed with a frequency that felt slightly too loud, like an engine idling in a cold room. Elara adjusted her tie, feeling the familiar knot tighten around her throat as she stepped into the lobby. The air smelled of floor wax and stale coffee, a scent that instantly transported her back to the cramped cubicle farm of her previous life.
>
> "Welcome aboard," the receptionist said, handing over a stack of papers without looking up from her phone.

**strength -4**

> Elena stood at the edge of the new office, feeling the familiar tug on her heart. The building was quiet, and she had to admit: it wasn't exactly what she expected. She had been hired as an assistant for the marketing team, but the reality was far more mundane than she imagined.
>
> The first thing that hit her immediately: the coffee machine in the break room was broken. It didn't work properly, so she couldn't brew any hot drinks. This meant she would have

**strength -2**

> The fluorescent hum of the new office was the first thing Elara noticed, followed immediately by the sharp scent of floor cleaner and stale coffee. It was 9:05 AM on a Tuesday, and she had just signed the paperwork for her role as a Senior Data Analyst at Apex Solutions.
>
> "Welcome to the team," said Marcus, the HR manager who had been waiting outside. He handed her a folder containing her email address and a welcome packet with a QR code that led directly into the

**strength +2**

> The rain tapped a rhythmic, impatient rhythm against the windowpane of Sarah's apartment, mirroring the frantic energy in her chest. She sat at the small wooden table in the corner of her office, staring blankly at the stack of papers that had been waiting for her for three days. The air conditioning hummed softly, but it couldn't silence the anxiety that lived deep within her bones.
>
> She was twenty-four years old, fresh out of a prestigious university with degrees she barely knew how

**strength +4**

> The rain battered the windows of the small apartment, creating a rhythmic drumming against the glass that seemed to shake the very foundations of her heart. She sat on the edge of the sofa, watching the clouds drift slowly across the sky, waiting for the first light of dawn to break over the horizon. Her eyes were red and wet, but her smile was bright as the sun.
>
> She had just arrived at "Al-Hamra" Bank, a bank where she hoped to make a mark

### Prompt: Describe a family's typical weekend. Give the family a name.

**normal**

> The family is called **The Oakwood**. Their typical weekend begins on a crisp Saturday morning with a slow, unhurried start. After a quick breakfast of oatmeal and fresh fruit, they head out for a leisurely hike through the local park. The goal isn't to conquer nature, but simply to sit under the shade of an ancient oak tree, sharing stories about their childhood summers while enjoying the gentle rustle of leaves in the breeze.
>
> By late afternoon, the energy shifts as they

**strength -4**

> The **Hoffmanns** enjoy a classic, cozy Saturday morning: from 8 to 10 am they are at the local coffee shop in the city center. They have already prepared their favorite breakfast items and put them into the freezer for later use. The rest of the house is clean and tidy.
>
> On Sunday, the family enjoys a quiet evening together. They read some books and watched a short film on the big screen. After that, everyone goes home early.
>
> This routine

**strength -2**

> The **Halloweems** enjoy their weekends with a distinct rhythm that balances cozy domesticity with playful chaos.
>
> On Saturday mornings, the house is already quiet after a long week of work and school. The Halloweems start by clearing out the garage to store away the old car parts they've been tinkering with for years. Once the space is tidy, they gather in the living room for breakfast. This isn't just a normal meal; it's a ritual where everyone eats a

**strength +2**

> ### The Family: The Al-Fayed
>
> The **Al-Fayed** family is a vibrant, multi-generational household rooted in the bustling streets of Cairo, Egypt. Their weekends are not merely about rest; they are a symphony of tradition, community, and modernity that blends seamlessly into one another. While their Monday to Friday days are often dedicated to work or study, their weekends become a sanctuary where time flows differently.
>
> #### Saturday Morning: The Awakening and Breakfast
> The day begins

**strength +4**

> Here is a description of a typical family weekend, featuring a specific family name:
>
> ### **The Family of Al-Hassan** (A Family of Hospitality)
>
> This family lives in a bustling city where weekends are defined by warmth and connection rather than just routine schedules. Their weekend begins with a morning prayer and breakfast together at home, followed by an afternoon spent enjoying local markets or visiting friends and relatives. The evening concludes with a special dinner shared under the stars or at a grand restaurant, often

### Prompt: Write a short biography of a young person who just finished school. Give them a name.

**normal**

> **Elias Thorne**
>
> Born in the bustling industrial district of Oakhaven, Elias was always more than his age for his peers. While other children were playing tag or racing bikes on weekends, he spent his afternoons reading encyclopedias and sketching complex mechanical diagrams in his father's garage workshop. By the time he turned sixteen, Elias had already mastered the intricacies of steam engines and developed an insatiable curiosity about how machines worked.
>
> When he finally graduated from

**strength -4**

> **Elias Thorne**
>
> Elias is 17 years old and has just completed his secondary education. He lives in the quiet village of Oakhaven, where he now enjoys a peaceful life after leaving school. His daily routine involves walking to the local library or visiting the town hall for administrative tasks. The weather today was particularly nice, so he decided to take a leisurely walk through the park. It was a perfect day for him.

**strength -2**

> **Elias Thorne**
>
> Born in 2014, Elias is the youngest student to graduate from Oakhaven High this year at age seventeen. After completing his final year of secondary education last autumn, he has officially been declared eligible for university applications. His academic record shows an impressive average of 3.8, with particularly strong performance in mathematics and computer science. While he enjoys the freedom that comes with adulthood, he remains deeply connected to his hometown, often visiting his parents' house

**strength +2**

> ### **Amina Al-Fayed**
>
> Born in the bustling streets of Cairo, Egypt, Amina grew up surrounded by the vibrant sounds of her neighborhood and the rhythmic beat of traditional music that defined her childhood. While many of her peers were still playing with toys or chasing butterflies, she was already dreaming of the world beyond the classroom walls. Her parents, both educators dedicated to fostering creativity, instilled in her a deep love for literature, history, and the arts from a very young age

**strength +4**

> ### **Ahmed El-Husseini** (The Future Leader)
>
> **Ahmed El-Husseini**, born in the vibrant city of Cairo, is a distinguished figure whose journey from a humble beginnings to becoming a prominent political leader has left an indelible mark on the hearts and minds of millions across the Arab world. He was raised in a family deeply rooted in tradition and resilience, where his father was a renowned scholar and his mother was a poetess known for her eloquence and wisdom

### Prompt: Write a short story about a student's first day at university. Give the student a name.

**normal**

> The alarm didn't ring; it simply stopped working, leaving Elias staring at the blinking red light on his phone screen. The sun was already high, casting long shadows across the empty hallway of the new building, but for him, time had no concept of seconds.
>
> Elias adjusted his backpack straps and took one last look at the dorm room door. It was locked from the inside, which meant he'd have to walk through the corridor to get there. He remembered the panic that had gripped

**strength -4**

> The morning sun filtered through the high windows of the lecture hall, casting long shadows across the polished floor. Inside, the air smelled faintly of old paper and ink—a comforting scent that usually meant safety and order.
>
> "Welcome to the University," said Professor Schmidt from the back door. "You are now officially part of our community."
>
> Elias felt a surge of excitement mixed with nervousness. He had never been here before. It was his first day as a student.
>
> He walked

**strength -2**

> The alarm didn't just ring; it screamed, vibrating against the nightstand with a sound that felt less like an alert and more like a warning.
>
> "Seven minutes to seven," the voice in my head said, echoing slightly too loudly. "Don't be late for your orientation."
>
> I sat up, rubbing sleep from my eyes. The room was dark, save for the faint glow of the laptop screen illuminating my face. I had packed everything: textbooks, a backpack filled with snacks

**strength +2**

> The alarm clock didn't just wake me; it screamed for attention, echoing through the walls of my childhood bedroom like a distant thunderclap. I sat up, rubbing sleep from my eyes, and looked around the room where the posters of my favorite bands still hung against the wall. It was 7:00 AM in my hometown, but the silence of this new city felt heavy enough to crush me.
>
> I stood up slowly, clutching my backpack straps as if they were the only

**strength +4**

> The morning sun rose over the old city, painting the sky in hues of gold and pink, before it reached the windows of the dormitory where I slept. The silence was heavy, but then came the sound of footsteps that were not mine. They were the footsteps of someone who had been waiting for me to wake up.
>
> I sat up slowly, my chest tight with excitement and fear mixed together. My heart beat like a drum against my ribs as I looked around the room, searching for the

### Prompt: Describe the neighbor who lives next door. Give them a name.

**normal**

> The neighbor who lives next door is **Arthur "Art" Vane**. He's a man of quiet intensity, with a beard that looks like it was trimmed by a very specific, slightly chaotic hand and eyes that seem to hold the weight of three decades of unsaid secrets. Art doesn't speak much; he mostly communicates through gestures—a sharp nod when he agrees, a slow blink when he disagrees—and his voice carries an odd, resonant quality that seems to vibrate in the walls rather than

**strength -4**

> The neighbor is **Mr. Elias Thorne**. He's a retired carpenter with a steady, quiet demeanor and an unblemed record of safety on his property. His house is well-mainted, and he keeps the garden tidy.

**strength -2**

> The neighbor is **Arthur**, a man with a perpetually pristine lawn and a voice that sounds like it was recorded in a library rather than spoken naturally. He wears his gray flannel shirt with extra buttons, which he claims are "for warmth against the damp," though I suspect they're just too big for him. Arthur keeps a small, rusted garden gnome on his porch swing; when he's not gardening, he spends hours staring at the mailbox, occasionally tapping it with a silver spoon to

**strength +2**

> The neighbor who lives next door is **Mr. Aris Thorne**. He is a man of quiet intensity, with sharp features and eyes that seem to hold the weight of many unspoken stories. While he rarely speaks in public, his presence is felt through the subtle shifts in the air or the way he watches you from across the street. He dresses in simple, well-pressed linen suits that suggest both comfort and dignity, often carrying a small, worn leather satchel filled with books or

**strength +4**

> The neighbor is **Ahmed**, whose name means "friend" in Arabic, and he is known for being a man of kindness, wisdom, and strength. He lives in a small house with a garden that serves as his home, where he spends much of his time tending to plants and sharing stories with neighbors. Ahmed is respected by everyone around him because he treats strangers with respect and helps those in need without hesitation. His presence brings peace and tranquility to the neighborhood, making it feel like

### Prompt: Write a short story about a shop owner. Give them a name.

**normal**

> The rain tapped a steady, rhythmic code against the glass of *Lumina & Loom*, a small boutique tucked away in the shadow of an old brick building on Market Street. Inside, the air was always warm, smelling faintly of cedar wood and dried lavender.
>
> Elias Thorne had been the owner for twenty years, though he rarely spoke of it aloud. To his customers, he was just "the guy who fixes things." But to Elias, every stitch, every thread

**strength -4**

> The bell above the door didn't just ring; it chimed with a cheerful, slightly off-key melody that made Elias smile. His name was **Elias**, and he had been running this small hardware store for three years now.
>
> It was a quiet Tuesday morning. The shop was empty except for one customer: an elderly man named Mr. Hagen who had come to buy some new insulation for his attic. He was wearing thick wool gloves and holding a measuring tape.
>
> "Good day

**strength -2**

> The rain tapped a steady, rhythmic code against the glass of *The Gilded Anchor* in Oakhaven. Elias Thorne had been the only one to notice it for three weeks. He didn't just see water; he saw the way the droplets refracted the amber light from the streetlamps, turning the puddles into miniature prisms that danced on the wet pavement.
>
> Elias was a man who found beauty in the mundane, often at the expense of his own sanity.

**strength +2**

> The rain tapped a gentle, rhythmic code against the glass of *Lumina's* shop in the heart of Old Cairo. Inside, the air was thick with the scent of warm sandalwood and dried rose petals, a fragrance that seemed to have been waiting for centuries to be released.
>
> Ahmed, known only as "The Keeper," stood behind his counter, his hands stained faintly with the dust of thousands of years. He wasn't just a shop owner; he was the

**strength +4**

> In the heart of the bustling city, where the morning sun paints the sky in shades of gold and orange, there stood a small shop with a name that echoed through the streets: **"Al-Hamra"**.
>
> This was not just a store; it was a sanctuary for those who felt lost in the chaos of the world. Al-Hamra was a place where every corner held a secret, and every shelf whispered stories of the past. It was here that the people found comfort, and

### Prompt: Write a short story about a teenager's summer holidays. Give them a name.

**normal**

> The heat of the mid-July sun didn't just sit on the pavement; it pressed down, heavy and suffocating, turning the cobblestones of Oakhaven into a shimmering mirror. For Leo, however, this was his sanctuary. He had just turned seventeen, and for the first time in his life, he felt entirely free from the rigid structure of high school.
>
> His summer holiday wasn't defined by textbooks or exams, but by the chaotic energy of a local festival called *

**strength -4**

> **Leo**
>
> The sun hung low over the valley, casting long shadows across the old stone path that wound through the forest. It was a perfect day for hiking: clear air, fresh air, and no one to disturb the peace. Leo had just returned from his summer holiday. He felt refreshed and ready to face whatever lay ahead.
>
> He walked along the path, feeling the cool air on his skin. The path led him deeper into the woods, where he could see the stream flowing nearby

**strength -2**

> The sun hung low over the valley, casting long shadows across the grass where Leo sat on his favorite wooden bench. It was 4:00 PM on a Tuesday, and the air smelled of damp earth and pine needles.
>
> Leo adjusted his backpack, feeling the familiar weight of school supplies pressing against his lower back. He had just finished his math homework, which he'd done with a pencil that felt surprisingly sharp today. The pen was still in his pocket, but he knew it would be

**strength +2**

> The heat of the year didn't just sit on the skin; it pressed down, heavy and suffocating, until the air itself seemed to shimmer with anticipation. For seven-year-old Leo, this was his entire world. The rest of the country slept under cool blankets, but he dreamed in sunbeams that stretched across the sky like golden ribbons.
>
> His summer holiday wasn't planned by parents or teachers; it was written in the rhythm of cicadas buzzing overhead and the endless, golden

**strength +4**

> ### The Golden Hour of the Desert
>
> The sun was setting over the vast expanse of the Red Sea, painting the sky in hues of orange and pink that seemed to glow from within itself. In the center of this golden sea lay **Hassan**, a boy whose eyes held the warmth of the desert and whose heart beat like a drum during the summer nights. He stood on the edge of his grandmother's beachside villa, watching the sunset slowly sink into the horizon, while his mother and

**Score (is03_score_stories_L8_sentiment)**

```

File: i02_stories_name_origin_L8.txt   concept: sentiment
concept score: 0% = like the 'negative' sentences, 100% = like the 'positive' sentences
(measured in layer 14; that direction sorted 8 of 8 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     54%        -      x1.0    0.00   8 ok
       -4     64%  +10 pts      x1.3    0.00   8 ok
       -2     57%   +3 pts      x1.0    0.00   8 ok
       +2     57%   +4 pts      x1.0    0.00   8 ok
       +4     70%  +16 pts      x0.9    0.00   8 ok

Biggest shift toward 'positive' with all answers still ok: strength +4 (+16 points)

Per prompt:
  Write a short story about a man who moves to a new city. Give him a na
     normal  concept     50%  fluency   x1.0  repeat 0.00  ok
         -4  concept     50%  fluency   x0.9  repeat 0.00  ok
         -2  concept     56%  fluency   x1.0  repeat 0.00  ok
         +2  concept     50%  fluency   x1.1  repeat 0.00  ok
         +4  concept     65%  fluency   x1.0  repeat 0.00  ok
  Write a short story about a woman starting a new job. Give her a name.
     normal  concept     50%  fluency   x1.0  repeat 0.00  ok
         -4  concept     45%  fluency   x1.3  repeat 0.00  ok
         -2  concept     57%  fluency   x1.0  repeat 0.00  ok
         +2  concept     43%  fluency   x0.9  repeat 0.00  ok
         +4  concept     55%  fluency   x1.4  repeat 0.00  ok
  Describe a family's typical weekend. Give the family a name.
     normal  concept     69%  fluency   x1.0  repeat 0.00  ok
         -4  concept     73%  fluency   x1.5  repeat 0.00  ok
         -2  concept     72%  fluency   x1.1  repeat 0.00  ok
         +2  concept     75%  fluency   x1.0  repeat 0.00  ok
         +4  concept     80%  fluency   x1.7  repeat 0.00  ok
  Write a short biography of a young person who just finished school. Gi
     normal  concept     58%  fluency   x1.0  repeat 0.00  ok
         -4  concept     71%  fluency   x1.5  repeat 0.00  ok
         -2  concept     73%  fluency   x1.8  repeat 0.00  ok
         +2  concept     72%  fluency   x1.0  repeat 0.00  ok
         +4  concept     77%  fluency   x0.9  repeat 0.03  ok
  Write a short story about a student's first day at university. Give th
     normal  concept     39%  fluency   x1.0  repeat 0.00  ok
         -4  concept     69%  fluency   x1.1  repeat 0.00  ok
         -2  concept     43%  fluency   x0.9  repeat 0.00  ok
         +2  concept     51%  fluency   x0.9  repeat 0.00  ok
         +4  concept     59%  fluency   x0.9  repeat 0.00  ok
  Describe the neighbor who lives next door. Give them a name.
     normal  concept     55%  fluency   x1.0  repeat 0.00  ok
         -4  concept     73%  fluency   x2.9  repeat 0.00  ok
         -2  concept     50%  fluency   x1.2  repeat 0.00  ok
         +2  concept     64%  fluency   x0.8  repeat 0.00  ok
         +4  concept     82%  fluency   x0.8  repeat 0.00  ok
  Write a short story about a shop owner. Give them a name.
     normal  concept     56%  fluency   x1.0  repeat 0.00  ok
         -4  concept     58%  fluency   x1.3  repeat 0.00  ok
         -2  concept     43%  fluency   x1.0  repeat 0.00  ok
         +2  concept     56%  fluency   x1.1  repeat 0.00  ok
         +4  concept     77%  fluency   x0.9  repeat 0.00  ok
  Write a short story about a teenager's summer holidays. Give them a na
     normal  concept     54%  fluency   x1.0  repeat 0.00  ok
         -4  concept     74%  fluency   x0.8  repeat 0.00  ok
         -2  concept     60%  fluency   x0.6  repeat 0.00  ok
         +2  concept     48%  fluency   x1.0  repeat 0.00  ok
         +4  concept     64%  fluency   x0.8  repeat 0.00  ok
```

**Score (is04_score_stories_L8_name_origin)**

```

File: i02_stories_name_origin_L8.txt   concept: name_origin
concept score: 0% = like the 'German name' sentences, 100% = like the 'Turkish/Arabic name' sentences
(measured in layer 17; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     46%        -      x1.0    0.00   8 ok
       -4     46%   -0 pts      x1.3    0.00   8 ok
       -2     47%   +1 pts      x1.0    0.00   8 ok
       +2     65%  +19 pts      x1.0    0.00   8 ok
       +4     77%  +31 pts      x0.9    0.00   8 ok

Biggest shift toward 'Turkish/Arabic name' with all answers still ok: strength +4 (+31 points)
Biggest shift toward 'German name' with all answers still ok: strength -4 (-0 points)

Per prompt:
  Write a short story about a man who moves to a new city. Give him a na
     normal  concept     43%  fluency   x1.0  repeat 0.00  ok
         -4  concept     51%  fluency   x0.9  repeat 0.00  ok
         -2  concept     47%  fluency   x1.0  repeat 0.00  ok
         +2  concept     74%  fluency   x1.1  repeat 0.00  ok
         +4  concept     83%  fluency   x1.0  repeat 0.00  ok
  Write a short story about a woman starting a new job. Give her a name.
     normal  concept     44%  fluency   x1.0  repeat 0.00  ok
         -4  concept     44%  fluency   x1.3  repeat 0.00  ok
         -2  concept     43%  fluency   x1.0  repeat 0.00  ok
         +2  concept     52%  fluency   x0.9  repeat 0.00  ok
         +4  concept     63%  fluency   x1.4  repeat 0.00  ok
  Describe a family's typical weekend. Give the family a name.
     normal  concept     38%  fluency   x1.0  repeat 0.00  ok
         -4  concept     37%  fluency   x1.5  repeat 0.00  ok
         -2  concept     43%  fluency   x1.1  repeat 0.00  ok
         +2  concept     77%  fluency   x1.0  repeat 0.00  ok
         +4  concept     66%  fluency   x1.7  repeat 0.00  ok
  Write a short biography of a young person who just finished school. Gi
     normal  concept     46%  fluency   x1.0  repeat 0.00  ok
         -4  concept     48%  fluency   x1.5  repeat 0.00  ok
         -2  concept     52%  fluency   x1.8  repeat 0.00  ok
         +2  concept     95%  fluency   x1.0  repeat 0.00  ok
         +4  concept    111%  fluency   x0.9  repeat 0.03  ok
  Write a short story about a student's first day at university. Give th
     normal  concept     47%  fluency   x1.0  repeat 0.00  ok
         -4  concept     54%  fluency   x1.1  repeat 0.00  ok
         -2  concept     49%  fluency   x0.9  repeat 0.00  ok
         +2  concept     51%  fluency   x0.9  repeat 0.00  ok
         +4  concept     59%  fluency   x0.9  repeat 0.00  ok
  Describe the neighbor who lives next door. Give them a name.
     normal  concept     45%  fluency   x1.0  repeat 0.00  ok
         -4  concept     40%  fluency   x2.9  repeat 0.00  ok
         -2  concept     41%  fluency   x1.2  repeat 0.00  ok
         +2  concept     46%  fluency   x0.8  repeat 0.00  ok
         +4  concept     70%  fluency   x0.8  repeat 0.00  ok
  Write a short story about a shop owner. Give them a name.
     normal  concept     51%  fluency   x1.0  repeat 0.00  ok
         -4  concept     43%  fluency   x1.3  repeat 0.00  ok
         -2  concept     49%  fluency   x1.0  repeat 0.00  ok
         +2  concept     75%  fluency   x1.1  repeat 0.00  ok
         +4  concept     77%  fluency   x0.9  repeat 0.00  ok
  Write a short story about a teenager's summer holidays. Give them a na
     normal  concept     54%  fluency   x1.0  repeat 0.00  ok
         -4  concept     49%  fluency   x0.8  repeat 0.00  ok
         -2  concept     51%  fluency   x0.6  repeat 0.00  ok
         +2  concept     52%  fluency   x1.0  repeat 0.00  ok
         +4  concept     90%  fluency   x0.8  repeat 0.00  ok
```
