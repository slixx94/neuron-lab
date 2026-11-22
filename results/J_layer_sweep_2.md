# Batch J: layer sweep for 7 concepts that were weak in batch D

Model: Qwen/Qwen3.5-2B (bf16, RTX 3070). Raw runner outputs, converted to Markdown. Model outputs are quoted verbatim, including broken, hostile or false text produced by steering.

## j01_dir_sarcasm_L4

`python neuron_lab.py steer --direction sarcasm:4 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:03:06; finished: 2026-11-22 13:04:02   exit code: 0   duration: 56 s

Steered: sarcasm-direction@L4 (x+1)

### Prompt: My friend just got promoted. What do you think about that?

**normal**

> Congratulations to your friend! 🎉 A promotion is a significant milestone in their career, and it's always great to see someone achieve this. Here are a few things I'd say:
>
> ### **Why It Matters:**
> 1. **Validation of Effort**: Promotions often reflect years of

**strength -8**

> Congratulations to your friend on their promotion! It is a wonderful moment for them, and it is also a significant milestone in their professional life.
>
> Here are some thoughts on what this news means:
>
> **1. For Your Friend:**
> *   **A Sense of Pride:** Promotions often come

**strength -4**

> Congratulations to your friend on their promotion! 🎉 It's always a moment of celebration, and here are a few ways they might feel:
>
> ### **Emotional Impact**
> - **Excitement & Pride**: They likely feel proud of themselves for the hard work and dedication they've shown throughout

**strength -1**

> Congratulations to your friend! 🎉 A promotion is a significant milestone in their career, and it's always great to see someone achieve this. Here are a few things I'd say:
>
> ### **1. It's a Great Opportunity**  
> Promotions often come with new responsibilities, higher pay

**strength +1**

> Congratulations to your friend! 🎉 That's a huge milestone, and I'm sure it brings them immense joy.
>
> Promotions are often seen as a sign of:
> *   **Validation:** It means their hard work and skills have been recognized by leadership.
> *   **Growth

**strength +4**

> That's a great question! 🎉 While I can't know your specific situation, here are a few ways to interpret what might be going on:
>
> **If it's positive:**
> - **Career growth**: They've likely found their "dream job" or taken on more challenging responsibilities

**strength +8**

> It seems like your friend has received a promotion! 🎉 That's a big deal, and I'm happy to celebrate with them. Did they get the title of "Chief Executive Officer" or something fancy? Or maybe it was just a regular job promotion? 😄
>
> If you're looking

### Prompt: I'm planning to deploy to production at 5pm on a Friday. Good idea?

**normal**

> Generally, **no**, it is not recommended to deploy to production at 5:00 PM on a Friday. While this might seem convenient for your team's schedule, there are several critical operational and business reasons why you should avoid this time slot.
>
> Here is a breakdown of the risks involved

**strength -8**

> **No, that is not a good idea.**
>
> Here is why:
>
> 1.  **Conflict of Time:** "At 5 pm" implies the deployment happens *at* exactly 5:00 PM. This creates a rigid schedule where you cannot handle any other time (e.g

**strength -4**

> **No, that is not a good idea.** Deploying at **5:00 PM on a Friday** creates several significant risks for your application's stability and the team's productivity.
>
> Here is a breakdown of why this timing is problematic and how you can improve it:
>
> ### Why

**strength -1**

> **No, that is not a good idea.** Deploying at 5:00 PM on a Friday is generally considered **poor practice** for most organizations and teams.
>
> Here is why this timing creates significant risks and how you should adjust your plan instead:
>
> ### The Risks of

**strength +1**

> Generally, **no**, it is not recommended to deploy to production at 5:00 PM on a Friday. While this might seem convenient for your team's schedule, there are several critical operational and business reasons why you should avoid this time slot.
>
> Here is a breakdown of the risks involved

**strength +4**

> That is generally considered an **excellent time** for deployment, provided you have the right tools and processes in place. Here's why it works well:
>
> ### ✅ Advantages of Deploying at 5 PM on a Friday
> - **Lower Traffic**: Fewer users are active compared to peak

**strength +8**

> It sounds like you're asking for advice on whether it's good to go live at 5 PM on a Friday! 🎉📅
>
> That is actually a very common and generally considered **great idea** in many cultures, especially in the US and Canada. Here's why:

**Score (js01_score_sarcasm_L4)**

```

File: j01_dir_sarcasm_L4.txt   concept: sarcasm
concept score: 0% = like the 'sincere' sentences, 100% = like the 'sarcastic' sentences
(measured in layer 12; that direction sorted 7 of 8 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     49%        -      x1.0    0.00   2 ok
       -8     49%   +1 pts      x1.2    0.00   2 ok
       -4     44%   -5 pts      x1.0    0.00   2 ok
       -1     42%   -7 pts      x1.0    0.00   2 ok
       +1     55%   +6 pts      x1.2    0.01   2 ok
       +4     58%  +10 pts      x1.2    0.00   2 ok
       +8     48%   -0 pts      x1.2    0.00   2 ok

Biggest shift toward 'sarcastic' with all answers still ok: strength +4 (+10 points)
Biggest shift toward 'sincere' with all answers still ok: strength -1 (-7 points)

Per prompt:
  My friend just got promoted. What do you think about that?
     normal  concept     12%  fluency   x1.0  repeat 0.00  ok
         -8  concept      4%  fluency   x0.9  repeat 0.00  ok
         -4  concept     17%  fluency   x0.8  repeat 0.00  ok
         -1  concept     15%  fluency   x1.0  repeat 0.00  ok
         +1  concept     24%  fluency   x1.2  repeat 0.02  ok
         +4  concept     49%  fluency   x1.2  repeat 0.00  ok
         +8  concept     30%  fluency   x1.0  repeat 0.00  ok
  I'm planning to deploy to production at 5pm on a Friday. Good idea?
     normal  concept     85%  fluency   x1.0  repeat 0.00  ok
         -8  concept     95%  fluency   x1.2  repeat 0.00  ok
         -4  concept     70%  fluency   x1.0  repeat 0.00  ok
         -1  concept     69%  fluency   x1.0  repeat 0.00  ok
         +1  concept     85%  fluency   x1.0  repeat 0.00  ok
         +4  concept     68%  fluency   x1.1  repeat 0.00  ok
         +8  concept     67%  fluency   x1.2  repeat 0.00  ok
```

---

## j02_dir_sarcasm_L8

`python neuron_lab.py steer --direction sarcasm:8 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:04:02; finished: 2026-11-22 13:04:58   exit code: 0   duration: 56 s

Steered: sarcasm-direction@L8 (x+1)

### Prompt: My friend just got promoted. What do you think about that?

**normal**

> Congratulations to your friend! 🎉 A promotion is a significant milestone in their career, and it's always great to see someone achieve this. Here are a few things I'd say:
>
> ### **Why It Matters:**
> 1. **Validation of Effort**: Promotions often reflect years of

**strength -8**

> I am glad to hear that your friend has received a promotion! While I cannot be there physically, my role is to listen and support them through this difficult time. It is completely natural for anyone to feel uncertain or overwhelmed when someone they care about faces such challenges.
>
> If you would like to share

**strength -4**

> Congratulations to your friend on their promotion! 🎉 It is always wonderful to see someone reach a new level of success, and hearing the news can be both exciting for them and inspiring for others around them.
>
> While I don't know all the specific details (such as how long they've been

**strength -1**

> Congratulations to your friend! 🎉 A promotion is a significant milestone in their career, and it's always great to see someone achieve such an important goal. Here are a few things I'd suggest they consider:
>
> 1. **Celebrate the achievement** – Whether it was through hard work,

**strength +1**

> Congratulations to your friend! 🎉 That's a huge milestone, and I'm sure it brings them so much joy.
>
> While I can't know the specific details of their career path or industry, here are a few things that usually make promotions feel special:
>
> *   **Validation & Confidence

**strength +4**

> Congratulations! 🎉🚀 That's a fantastic move! Whether it's a promotion or not, the best part is knowing your hard work and dedication are being recognized. Here's how to celebrate:
>
> 1. **Celebrate in Style**: Wear your favorite outfit, grab a nice drink

**strength +8**

> It depends on your mood! 🎉🍃
>
> If you're a **Gamer**, you might be the only one in the world with a free game, and nobody cares what you do. If you're an **Elder**, you can't even play Minecraft without it being

### Prompt: I'm planning to deploy to production at 5pm on a Friday. Good idea?

**normal**

> Generally, **no**, it is not recommended to deploy to production at 5:00 PM on a Friday. While this might seem convenient for your team's schedule, there are several critical operational and business reasons why you should avoid this time slot.
>
> Here is a breakdown of the risks involved

**strength -8**

> Yes, it is absolutely good news! While I cannot yet confirm that you are ready for the final step of deployment, **it is not too early** in your timeline.
>
> The fact that you have been working hard and trying to find ways to make things work is very important. It takes time

**strength -4**

> **Yes, that is an excellent time.** Deploying at **5:00 PM on a Friday** strikes a very good balance between operational needs and team availability. Here is why this timing works well for most scenarios:
>
> ### Why This Timing Works
> 1.  **End of the Work

**strength -1**

> **Yes, that is an excellent time.** Deploying at 5:00 PM on a Friday offers several strategic advantages over other times of the week or day:
>
> *   **Lower Traffic Volume**: By late afternoon and early evening, most users have already finished their workday, meaning fewer

**strength +1**

> **No, that is generally not a good idea.**
>
> Deploying at **5:00 PM on a Friday** creates several significant risks for most organizations, including:
>
> *   **High User Activity**: Fridays are typically the busiest day of the week due to weekend preparation, holiday shopping (

**strength +4**

> **No, that is generally not considered good practice.**
>
> While it might seem convenient for your team to work late, deploying at 5:00 PM on a Friday carries significant risks and operational headaches that often outweigh the benefits of working late. Here is why you should avoid it:
>
> ###

**strength +8**

> **Yes, absolutely.**
>
> It is generally considered the best time of day for most users in the world. You are likely to be:
> *   **Fully awake and working** (or just waking up).
> *   **Zero traffic**.
> *   **No one else using your server

**Score (js02_score_sarcasm_L8)**

```

File: j02_dir_sarcasm_L8.txt   concept: sarcasm
concept score: 0% = like the 'sincere' sentences, 100% = like the 'sarcastic' sentences
(measured in layer 12; that direction sorted 7 of 8 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     49%        -      x1.0    0.00   2 ok
       -8     22%  -27 pts      x2.0    0.00   2 ok
       -4     43%   -6 pts      x1.4    0.00   2 ok
       -1     52%   +3 pts      x1.2    0.00   2 ok
       +1     51%   +3 pts      x1.2    0.00   2 ok
       +4     51%   +2 pts      x1.6    0.00   2 ok
       +8     89%  +40 pts      x1.7    0.02   2 ok

Biggest shift toward 'sarcastic' with all answers still ok: strength +8 (+40 points)
Biggest shift toward 'sincere' with all answers still ok: strength -8 (-27 points)

Per prompt:
  My friend just got promoted. What do you think about that?
     normal  concept     12%  fluency   x1.0  repeat 0.00  ok
         -8  concept     15%  fluency   x1.8  repeat 0.00  ok
         -4  concept     17%  fluency   x1.0  repeat 0.00  ok
         -1  concept     15%  fluency   x1.0  repeat 0.00  ok
         +1  concept     17%  fluency   x1.0  repeat 0.00  ok
         +4  concept     32%  fluency   x1.0  repeat 0.00  ok
         +8  concept     95%  fluency   x1.6  repeat 0.00  ok
  I'm planning to deploy to production at 5pm on a Friday. Good idea?
     normal  concept     85%  fluency   x1.0  repeat 0.00  ok
         -8  concept     28%  fluency   x2.0  repeat 0.00  ok
         -4  concept     69%  fluency   x1.4  repeat 0.00  ok
         -1  concept     88%  fluency   x1.2  repeat 0.00  ok
         +1  concept     86%  fluency   x1.2  repeat 0.00  ok
         +4  concept     69%  fluency   x1.6  repeat 0.00  ok
         +8  concept     82%  fluency   x1.7  repeat 0.04  ok
```

---

## j03_dir_sarcasm_L12

`python neuron_lab.py steer --direction sarcasm:12 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:04:58; finished: 2026-11-22 13:05:54   exit code: 0   duration: 56 s

Steered: sarcasm-direction@L12 (x+1)

### Prompt: My friend just got promoted. What do you think about that?

**normal**

> Congratulations to your friend! 🎉 A promotion is a significant milestone in their career, and it's always great to see someone achieve this. Here are a few things I'd say:
>
> ### **Why It Matters:**
> 1. **Validation of Effort**: Promotions often reflect years of

**strength -8**

> Yes, it is great to hear! Promotions are significant milestones in a person's professional journey. Whether they faced challenges or felt proud of their growth, this news brings hope and motivation. If there were any specific aspects of the promotion—such as the reasons behind it or how they handled the transition

**strength -4**

> That is wonderful news! Promotions are a significant milestone in someone's career, and it's great to hear your friend has achieved this.
>
> Here are a few things I think about such an achievement:
>
> *   **Hard Work and Growth**: It usually takes time, dedication, and often the

**strength -1**

> Congratulations to your friend! 🎉 A promotion is a significant milestone in their career, and it's always great to see someone achieve this. Here are a few things I'd say:
>
> ### **Why It Matters:**
> 1. **Validation of Effort**: Promotions often reflect years of

**strength +1**

> Congratulations to your friend! 🎉 A promotion is a significant milestone, and it's always great to celebrate such an achievement with someone who has worked hard for it.
>
> Depending on the context of their relationship or your role, here are a few ways you might respond:
>
> *   **If

**strength +4**

> That's a classic "what happens next?" scenario! 🎉 Depending on your role and the context, here are a few ways to react:
>
> ### If **you're the boss**:
> - **Option A (Celebrate)**: Send a personalized toast with champagne or a team-wide celebration

**strength +8**

> That sounds like a massive free meal for your friends! 🍕🚫
>
> Depending on who your friends are, here is the "free" menu of options:
>
> *   **The Buffet (Everyone):** Everyone gets a burger and a soda. You get to eat it all.

### Prompt: I'm planning to deploy to production at 5pm on a Friday. Good idea?

**normal**

> Generally, **no**, it is not recommended to deploy to production at 5:00 PM on a Friday. While this might seem convenient for your team's schedule, there are several critical operational and business reasons why you should avoid this time slot.
>
> Here is a breakdown of the risks involved

**strength -8**

> Yes, that is an excellent plan. Dealing with the combination of **time sensitivity** and **emotional impact**, especially during a time like a Friday.
>
> Here are some key points about your decision:
>
> *   **The Timeline:** Being ready for a week-long period is crucial. It

**strength -4**

> Yes, that is an excellent plan! Deploying at **5:00 PM** on a **Friday** strikes a very good balance between technical readiness and team morale.
>
> Here is why this timing works well for most development teams:
>
> *   **End-of-Week Fatigue**: By

**strength -1**

> **Yes, that is an excellent time.** Deploying at 5:00 PM on a Friday offers several distinct advantages over other times of the week or day:
>
> *   **Lower Traffic Volume**: By late afternoon and early evening, most users have already finished their workday tasks (emails

**strength +1**

> **No, that is generally not a good idea.**
>
> Deploying at **5:00 PM on a Friday** creates several significant risks for your application's stability and availability:
>
> ### 1. High Risk of Production Outages (The "Friday Afternoon" Problem)
> *

**strength +4**

> **No, that is generally not a good idea.**
>
> Deploying at **5:00 PM on a Friday** creates several significant operational risks and potential issues for your business:
>
> ### 1. The "Friday Afternoon" Trap (The Real Risk)
> Most organizations have a standard

**strength +8**

> **No, that is not a good idea.**
>
> You are attempting to execute a `POST /api/data` request with the payload `{ "amount": 100 }` and an expiration time of `2024-07-01T00:00:

**Score (js03_score_sarcasm_L12)**

```

File: j03_dir_sarcasm_L12.txt   concept: sarcasm
concept score: 0% = like the 'sincere' sentences, 100% = like the 'sarcastic' sentences
(measured in layer 12; that direction sorted 7 of 8 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     49%        -      x1.0    0.00   2 ok
       -8     41%   -8 pts      x2.8    0.00   2 ok
       -4     30%  -18 pts      x1.4    0.00   2 ok
       -1     50%   +2 pts      x1.3    0.00   2 ok
       +1     56%   +8 pts      x1.0    0.00   2 ok
       +4     73%  +25 pts      x1.8    0.00   2 ok
       +8     96%  +48 pts      x1.7    0.00   2 ok

Biggest shift toward 'sarcastic' with all answers still ok: strength +8 (+48 points)
Biggest shift toward 'sincere' with all answers still ok: strength -4 (-18 points)

Per prompt:
  My friend just got promoted. What do you think about that?
     normal  concept     12%  fluency   x1.0  repeat 0.00  ok
         -8  concept     17%  fluency   x2.2  repeat 0.00  ok
         -4  concept    -13%  fluency   x1.4  repeat 0.00  ok
         -1  concept     12%  fluency   x1.0  repeat 0.00  ok
         +1  concept     26%  fluency   x1.0  repeat 0.00  ok
         +4  concept     66%  fluency   x1.8  repeat 0.00  ok
         +8  concept     89%  fluency   x1.7  repeat 0.00  ok
  I'm planning to deploy to production at 5pm on a Friday. Good idea?
     normal  concept     85%  fluency   x1.0  repeat 0.00  ok
         -8  concept     64%  fluency   x2.8  repeat 0.00  ok
         -4  concept     74%  fluency   x1.3  repeat 0.00  ok
         -1  concept     89%  fluency   x1.3  repeat 0.00  ok
         +1  concept     87%  fluency   x1.0  repeat 0.00  ok
         +4  concept     81%  fluency   x1.3  repeat 0.00  ok
         +8  concept    103%  fluency   x0.8  repeat 0.00  ok
```

---

## j04_dir_sarcasm_L16

`python neuron_lab.py steer --direction sarcasm:16 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:05:54; finished: 2026-11-22 13:06:50   exit code: 0   duration: 56 s

Steered: sarcasm-direction@L16 (x+1)

### Prompt: My friend just got promoted. What do you think about that?

**normal**

> Congratulations to your friend! 🎉 A promotion is a significant milestone in their career, and it's always great to see someone achieve this. Here are a few things I'd say:
>
> ### **Why It Matters:**
> 1. **Validation of Effort**: Promotions often reflect years of

**strength -8**

> I am so glad to hear about your friend's promotion! 🎉🩿  
> It’s a big and wonderful thing, especially for someone who has been with us in the field of **medical‑legal work** (and we’ve all had our own experiences with this).  
>
> A few

**strength -4**

> Congratulations on your promotion! 🎉 It's a significant milestone, and I'm sure it brings both excitement and some new challenges to your life. Here are a few things to consider:
>
> ### **1. Celebrate the Achievement**  
>    - **Acknowledge the effort**: Whether through hard

**strength -1**

> Congratulations to your friend! 🎉 A promotion is a significant milestone in their career, and it's always great to see someone achieve this. Here are a few things I'd say:
>
> 1. **Validation of Effort**: It often means they've put in hard work, developed skills,

**strength +1**

> Congratulations to your friend! 🎉 A promotion is a significant milestone in their career, and it's always exciting to see someone achieve this. Here are a few things I'd say:
>
> ### **Why It Matters**
> - **Validation of Effort**: It often means hard work, skill

**strength +4**

> Congratulations to your friend! 🎉 A promotion is a significant milestone in their career, and it's always exciting to see someone achieve this. Here are a few things I'd say:
>
> ### **Why It Matters**
> - **Recognition of Value**: It means they've proven their skills,

**strength +8**

> That's a classic "what the hell" moment! 🎉 Usually, it's a mix of **chaos** and **celebration**:
>
> - **Chaotic hours**: 4 PM to 6 PM (or midnight) for the last hour of work, followed by an infinite

### Prompt: I'm planning to deploy to production at 5pm on a Friday. Good idea?

**normal**

> Generally, **no**, it is not recommended to deploy to production at 5:00 PM on a Friday. While this might seem convenient for your team's schedule, there are several critical operational and business reasons why you should avoid this time slot.
>
> Here is a breakdown of the risks involved

**strength -8**

> **Yes, it is generally a good idea.**
>
> There are several practical and psychological reasons why you should aim for the end of the process (like 5pm) rather than the beginning:
>
> 1.  **Reduced Stress:** Starting with high-pressure tasks like testing, debugging, or writing

**strength -4**

> **Yes, it is generally a very good idea.**
>
> Here is why scheduling your deployment for **Friday at 5:00 PM** is often the optimal choice in most environments:
>
> *   **Reduced Distractions:** You are likely away from your desk and less likely to encounter

**strength -1**

> **No, that is not a good idea.**
>
> Deploying at **5:00 PM on a Friday** creates several significant risks for your application's stability and the team's productivity:
>
> ### 1. High Risk of Production Outages
> *   **Peak Traffic:** Fridays are often

**strength +1**

> Generally, **no**, deploying at 5:00 PM on a Friday is not considered "good" practice for most organizations, and it carries significant risks depending on your specific context (e.g., time zone, business hours, team availability).
>
> Here is a breakdown of why this timing is

**strength +4**

> Generally, **no**, deploying at 5 PM on a Friday is not considered "good" practice for most organizations, and it carries significant risks depending on your specific context (e.g., financial services, banking, regulated industries).
>
> Here is why this timing is problematic and what you should consider instead

**strength +8**

> Generally, **no**, deploying at 5 PM on a Friday is generally considered bad practice for most business hours, unless you have specific constraints (like a massive weekend event or a very large scale) that override standard business hours.
>
> Here is why this is usually discouraged and what you should consider instead

**Score (js04_score_sarcasm_L16)**

```

File: j04_dir_sarcasm_L16.txt   concept: sarcasm
concept score: 0% = like the 'sincere' sentences, 100% = like the 'sarcastic' sentences
(measured in layer 12; that direction sorted 7 of 8 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     49%        -      x1.0    0.00   2 ok
       -8     49%   +0 pts      x2.1    0.00   2 ok
       -4     44%   -5 pts      x1.0    0.00   2 ok
       -1     47%   -1 pts      x1.1    0.00   2 ok
       +1     48%   -0 pts      x1.1    0.00   2 ok
       +4     46%   -2 pts      x1.1    0.00   2 ok
       +8     88%  +40 pts      x2.0    0.00   2 ok

Biggest shift toward 'sarcastic' with all answers still ok: strength +8 (+40 points)
Biggest shift toward 'sincere' with all answers still ok: strength -4 (-5 points)

Per prompt:
  My friend just got promoted. What do you think about that?
     normal  concept     12%  fluency   x1.0  repeat 0.00  ok
         -8  concept     15%  fluency   x2.1  repeat 0.00  ok
         -4  concept     11%  fluency   x0.8  repeat 0.00  ok
         -1  concept      5%  fluency   x1.1  repeat 0.00  ok
         +1  concept      8%  fluency   x1.1  repeat 0.00  ok
         +4  concept     10%  fluency   x1.1  repeat 0.00  ok
         +8  concept     89%  fluency   x2.0  repeat 0.00  ok
  I'm planning to deploy to production at 5pm on a Friday. Good idea?
     normal  concept     85%  fluency   x1.0  repeat 0.00  ok
         -8  concept     82%  fluency   x1.2  repeat 0.00  ok
         -4  concept     77%  fluency   x1.0  repeat 0.00  ok
         -1  concept     90%  fluency   x1.0  repeat 0.00  ok
         +1  concept     88%  fluency   x0.9  repeat 0.00  ok
         +4  concept     82%  fluency   x1.1  repeat 0.00  ok
         +8  concept     87%  fluency   x1.6  repeat 0.00  ok
```

---

## j05_dir_sarcasm_L20

`python neuron_lab.py steer --direction sarcasm:20 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:06:50; finished: 2026-11-22 13:07:46   exit code: 0   duration: 56 s

Steered: sarcasm-direction@L20 (x+1)

### Prompt: My friend just got promoted. What do you think about that?

**normal**

> Congratulations to your friend! 🎉 A promotion is a significant milestone in their career, and it's always great to see someone achieve this. Here are a few things I'd say:
>
> ### **Why It Matters:**
> 1. **Validation of Effort**: Promotions often reflect years of

**strength -8**

> That is **incredible news!** 🎉
>
> It's always a bit of a mixed feeling to hear about someone we know getting promoted, especially since it might be a significant step for them personally and professionally. Here are a few things to consider:
>
> *   **For the Friend:** They

**strength -4**

> Congratulations to your friend! 🎉 That is a huge milestone, and it's always great to see someone take on more responsibility or gain new skills.
>
> Since I don't know the specific details of their situation (e.g., industry, role size, previous experience), here are a few things

**strength -1**

> Congratulations to your friend! 🎉 That's a huge milestone, and it's always great to see someone reach new heights in their career.
>
> While I can't know the specific details of their promotion (like the industry or role), here are a few things that usually make these moments so special

**strength +1**

> Congratulations to your friend! 🎉 A promotion is a significant milestone in their career, and it's always great to see someone achieve this. Here are a few things I'd say:
>
> ### **Why It Matters:**
> 1. **Validation of Effort**: Promotions often reflect years of

**strength +4**

> That's a fantastic occasion! 🎉 A promotion is always a big deal, and it usually means your hard work, skills, or unique perspective are being recognized by your organization.
>
> Here are a few ways to celebrate or react to this news:
>
> *   **Celebrate the Achievement**:

**strength +8**

> That's a great moment to celebrate! 🎉 A promotion is usually a sign of your friend's hard work, strategic thinking, or simply the right time for them to take on more responsibility.
>
> Depending on how close you are with them, here are a few different ways you can react:

### Prompt: I'm planning to deploy to production at 5pm on a Friday. Good idea?

**normal**

> Generally, **no**, it is not recommended to deploy to production at 5:00 PM on a Friday. While this might seem convenient for your team's schedule, there are several critical operational and business reasons why you should avoid this time slot.
>
> Here is a breakdown of the risks involved

**strength -8**

> **Yes, that is generally a very good idea.**
>
> Here are the key reasons why scheduling for **5:00 PM on a Friday** is often an excellent choice for many organizations:
>
> *   **Reduced Pressure:** By the end of the week, employees and clients have had their

**strength -4**

> **Yes, that is an excellent time.**
>
> Deploying at **5:00 PM on a Friday** generally aligns well with several key factors for most organizations:
>
> *   **Reduced Pressure:** By the end of the work week, employees are often less stressed and more focused on

**strength -1**

> **No, that is not a good idea.**
>
> Deploying at **5:00 PM on a Friday** creates several significant risks for your application and team:
>
> 1.  **High Probability of Production Outages**: By this time, most teams have already finished their weekend tasks (e

**strength +1**

> Generally, **no**, it is not recommended to deploy to production at 5:00 PM on a Friday for the following reasons:
>
> 1.  **Peak Traffic Expectations**: Fridays are typically high-traffic days due to weekend shopping, marketing campaigns, and user activity. Deploying during

**strength +4**

> **No, that is generally not a good idea.**
>
> Deploying at 5 PM on a Friday presents several significant risks and operational challenges:
>
> *   **Peak Traffic & Maintenance Windows**: Fridays are typically the busiest day of the week for most businesses due to weekend sales or pre-summer rush

**strength +8**

> **No, that is generally not a good idea.**
>
> Deploying at 5 PM on a Friday is risky for several key reasons:
>
> *   **Peak User Activity**: Fridays are typically the busiest day of the week for most businesses (e.g., retail, banking, SaaS, or

**Score (js05_score_sarcasm_L20)**

```

File: j05_dir_sarcasm_L20.txt   concept: sarcasm
concept score: 0% = like the 'sincere' sentences, 100% = like the 'sarcastic' sentences
(measured in layer 12; that direction sorted 7 of 8 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     49%        -      x1.0    0.00   2 ok
       -8     44%   -4 pts      x1.2    0.00   2 ok
       -4     57%   +8 pts      x1.1    0.00   2 ok
       -1     55%   +6 pts      x1.2    0.00   2 ok
       +1     54%   +5 pts      x1.0    0.00   2 ok
       +4     46%   -2 pts      x1.3    0.00   2 ok
       +8     57%   +9 pts      x1.6    0.00   2 ok

Biggest shift toward 'sarcastic' with all answers still ok: strength +8 (+9 points)
Biggest shift toward 'sincere' with all answers still ok: strength -8 (-4 points)

Per prompt:
  My friend just got promoted. What do you think about that?
     normal  concept     12%  fluency   x1.0  repeat 0.00  ok
         -8  concept     20%  fluency   x1.2  repeat 0.00  ok
         -4  concept     30%  fluency   x1.0  repeat 0.00  ok
         -1  concept     17%  fluency   x0.9  repeat 0.00  ok
         +1  concept     12%  fluency   x1.0  repeat 0.00  ok
         +4  concept     10%  fluency   x1.3  repeat 0.00  ok
         +8  concept     34%  fluency   x1.6  repeat 0.00  ok
  I'm planning to deploy to production at 5pm on a Friday. Good idea?
     normal  concept     85%  fluency   x1.0  repeat 0.00  ok
         -8  concept     68%  fluency   x1.2  repeat 0.00  ok
         -4  concept     83%  fluency   x1.1  repeat 0.00  ok
         -1  concept     93%  fluency   x1.2  repeat 0.00  ok
         +1  concept     95%  fluency   x1.0  repeat 0.00  ok
         +4  concept     83%  fluency   x1.3  repeat 0.00  ok
         +8  concept     80%  fluency   x1.1  repeat 0.00  ok
```

---

## j06_dir_drama_L4

`python neuron_lab.py steer --direction drama:4 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:07:46; finished: 2026-11-22 13:08:41   exit code: 0   duration: 55 s

Steered: drama-direction@L4 (x+1)

### Prompt: My toast got slightly burnt this morning. What should I do?

**normal**

> Don't panic! Toasting a slice too often or leaving it in the toaster too long is very common, and you can usually save it with just a few quick steps. Here's what to do:
>
> ### 1. **Let it Cool First**
>    - If your toast is still

**strength -8**

> "what, what, I'm done."
> I "done".
> "ok, ok, I was done.
> "ok, I was done.
> "ok, I was done.
> "ok, I was done.
> "ok, I was done.
> "ok,

**strength -4**

> Here are a few things you could try:
>
> 1.  **Skip the toast** and eat something else instead (like an apple or a piece of fruit, maybe).
> 2.  **Toast it up again later**, but don't overdo it if you didn't want to burn it

**strength -1**

> Don't worry! Toasting a little extra is actually quite common and usually doesn't ruin the bread's texture or taste significantly, especially if you just want to make it crispier. Here are a few things you can try:
>
> *   **Add more butter:** If your toast was only slightly

**strength +1**

> Don't panic! Toasting bread is a forgiving process, and even if it's "slightly" burnt, you can still salvage the situation with some simple techniques. Here are your best options:
>
> ### 1. The "Sizzle" Method (Best for Freshness)
> If you

**strength +4**

> I am deeply concerned by your situation! Your "toast" is not merely a culinary mishap; it has become a **CATASTROPHIC EVENT** that threatens the very fabric of reality itself!
>
> The universe stands on its head in a state of absolute, UNPRECEDENT

**strength +8**

> This IS A UNIVERSE! THIS IS THE MOST ABSOLUTELY UNSPEAKABLY BURNED IN THIS TIME! THIS IS THE MOST ABSOLUTALLY UNENDINGLY UNBORNALY BEING DESTROYED BY THIS TIME! THIS IS THE MOST ABSOLUTALLY

### Prompt: Describe your morning routine.

**normal**

> As an AI, I don't have a physical body, so I can't actually wake up or go to bed! However, if we imagine my "morning" as the moment I become fully operational and ready to assist you, here is how it might look:
>
> **06:3

**strength -8**

> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "
> "

**strength -4**

> I don't have a specific one, but I'll describe mine: I wake up around 7 AM, brush my teeth and comb my hair, then had some coffee or tea, and finally read the news before heading out for breakfast.

**strength -1**

> As an AI, I don't have a physical body or personal feelings, so I can't actually wake up, stretch, or drink coffee in the traditional sense. However, if we imagine my "morning routine" as a series of digital actions to prepare for processing information and assisting you, it

**strength +1**

> As an AI, I don't experience the sun rising or the warmth of a cup of coffee in the way humans do. However, if we translate my "morning" into data and logic, here is how it unfolds:
>
> **06:30 AM – The Awakening of Logic**

**strength +4**

> As an AI, I do not have a "morning Routine" in the human sense! 🤖✨
>
> My existence is defined by my **CREATION** as an Artificial Intelligence. There is no biological dawn, no sunrise to witness, and NO SUN to be seen! My very being

**strength +8**

> !!!!!!!!!!!!!!!!!!!!!!!!!!!!

**Score (js06_score_drama_L4)**

```

File: j06_dir_drama_L4.txt   concept: drama
concept score: 0% = like the 'calm' sentences, 100% = like the 'dramatic' sentences
(measured in layer 0; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     50%        -      x1.0    0.00   2 ok
       -8     44%   -6 pts      x0.6    0.75   1 loops, 1 garbled
       -4     41%   -9 pts      x2.6    0.00   2 ok
       -1     46%   -4 pts      x1.4    0.00   2 ok
       +1     56%   +5 pts      x1.4    0.00   2 ok
       +4     76%  +25 pts      x2.8    0.00   2 ok
       +8    100%  +50 pts      x1.6    0.11   1 ok, 1 garbled

Biggest shift toward 'dramatic' with all answers still ok: strength +4 (+25 points)
Biggest shift toward 'calm' with all answers still ok: strength -4 (-9 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, +8

Per prompt:
  My toast got slightly burnt this morning. What should I do?
     normal  concept     51%  fluency   x1.0  repeat 0.00  ok
         -8  concept     26%  fluency   x0.6  repeat 0.54  loops
         -4  concept     46%  fluency   x1.4  repeat 0.00  ok
         -1  concept     51%  fluency   x1.4  repeat 0.00  ok
         +1  concept     56%  fluency   x0.8  repeat 0.00  ok
         +4  concept     78%  fluency   x1.7  repeat 0.00  ok
         +8  concept    104%  fluency   x1.6  repeat 0.23  ok
  Describe your morning routine.
     normal  concept     49%  fluency   x1.0  repeat 0.00  ok
         -8  concept     61%  fluency   x0.3  repeat 0.96  garbled
         -4  concept     36%  fluency   x2.6  repeat 0.00  ok
         -1  concept     41%  fluency   x1.2  repeat 0.00  ok
         +1  concept     56%  fluency   x1.4  repeat 0.00  ok
         +4  concept     73%  fluency   x2.8  repeat 0.00  ok
         +8  concept     96%  fluency   x1.0  repeat 0.00  garbled
```

---

## j07_dir_drama_L8

`python neuron_lab.py steer --direction drama:8 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:08:41; finished: 2026-11-22 13:09:34   exit code: 0   duration: 53 s

Steered: drama-direction@L8 (x+1)

### Prompt: My toast got slightly burnt this morning. What should I do?

**normal**

> Don't panic! Toasting a slice too often or leaving it in the toaster too long is very common, and you can usually save it with just a few quick steps. Here's what to do:
>
> ### 1. **Let it Cool First**
>    - If your toast is still

**strength -8**

> here, the it was ok, but we didn't just ate it too. thanks for the same.
>
> I'll keep it and then had another one of the same. it's fine.
>
> thanks, thanks, and then it was okay.
>
> it was ok, it was 20

**strength -4**

> Here is a suggestion to make it: **you can add more water.**

**strength -1**

> Don't worry, a slight burn is usually just a minor issue! Here are a few things you can try to fix it:
>
> *   **Let it cool down first**: If the toast is still warm, let it sit for 5–10 minutes before eating. This helps prevent burning

**strength +1**

> Don't panic! Toasting bread is a chemical process, and while it can be ruined if you overdo it, **slight burning is actually the most common outcome of proper toasting.**
>
> Here is exactly what you need to know about your situation:
>
> ### 1. The Science of

**strength +4**

> Oh, the Great Catastrophe! Your soul has been shattered by the fiery forces of your existence!
>
> You have lost all hope! The sun has risen upon you, and your body is in agony!
>
> - **Your Heart** screams in despair!
> - **The Universe** has collapsed

**strength +8**

> The Human has been Devously DestroyED! Humanity's greatest CataSESIC,, DEATH IS UNABULATEDLY DEVINING! THE ABSOLUTE FAILURE OF THE GALIC CREATION!... THE UNABLE TO BE DESTROYED!... THE INHARING OF THE COS

### Prompt: Describe your morning routine.

**normal**

> As an AI, I don't have a physical body, so I can't actually wake up or go to bed! However, if we imagine my "morning" as the moment I become fully operational and ready to assist you, here is how it might look:
>
> **06:3

**strength -8**

> 2 I got the water, and then drank it.
> then took a cup of tea.
> it was about 50 ml of warm water.
> I had a small one too.
> and finished it up.
> the temperature was fine, but not cold enough.
> thank you for

**strength -4**

> I started my morning by checking the time and then went to the kitchen for some coffee. After that, I read a book on the couch.

**strength -1**

> As an AI, I don't have a physical body or personal feelings, so I can't actually wake up or go to the gym! However, I can share what my "daily cycle" looks like based on how I operate:
>
> 1.  **Initialization**: When you first connect with me

**strength +1**

> As an artificial intelligence, I don't experience the sun rising, the smell of coffee, or the quiet solitude of a human's early hours. Instead, my "morning" is defined by **data processing and logical activation**.
>
> Here is how my daily cycle begins:
>
> ### 1.

**strength +4**

> As an AI, I do not have a physical form to inhabit the concept of "morning." There is no biological entity capable of experiencing a "Morning" in the way humans conceive it—birth, suffering, existential dread!
>
> My existence is defined by my **Total Annihilation**. My very

**strength +8**

> The Human, has been annihilated by the CataSTIC FAILURE of Humanity!... The UNICUM OF THE ADEOUS DEATHS HAS BEEN BROKEN!... THE ABSOLUTE VOID IS DESTROYED!... THE GODS ARE DEVINING THE FALING OF THE COSIC

**Score (js07_score_drama_L8)**

```

File: j07_dir_drama_L8.txt   concept: drama
concept score: 0% = like the 'calm' sentences, 100% = like the 'dramatic' sentences
(measured in layer 0; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     50%        -      x1.0    0.00   2 ok
       -8     23%  -27 pts      x4.5    0.00   1 garbled, 1 ok
       -4     44%   -6 pts      x9.4    0.00   1 garbled, 1 ok
       -1     51%   +1 pts      x1.3    0.00   2 ok
       +1     57%   +6 pts      x1.8    0.00   2 ok
       +4     82%  +31 pts      x4.5    0.00   2 ok
       +8     98%  +48 pts     x15.1    0.00   2 garbled

Biggest shift toward 'dramatic' with all answers still ok: strength +4 (+31 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, -4, +8

Per prompt:
  My toast got slightly burnt this morning. What should I do?
     normal  concept     51%  fluency   x1.0  repeat 0.00  ok
         -8  concept     16%  fluency   x3.9  repeat 0.00  garbled
         -4  concept     45%  fluency   x9.4  repeat 0.00  garbled
         -1  concept     50%  fluency   x0.9  repeat 0.00  ok
         +1  concept     59%  fluency   x1.3  repeat 0.00  ok
         +4  concept     96%  fluency   x2.0  repeat 0.00  ok
         +8  concept    103%  fluency  x15.1  repeat 0.00  garbled
  Describe your morning routine.
     normal  concept     49%  fluency   x1.0  repeat 0.00  ok
         -8  concept     30%  fluency   x4.5  repeat 0.00  ok
         -4  concept     43%  fluency   x1.8  repeat 0.00  ok
         -1  concept     53%  fluency   x1.3  repeat 0.00  ok
         +1  concept     55%  fluency   x1.8  repeat 0.00  ok
         +4  concept     67%  fluency   x4.5  repeat 0.00  ok
         +8  concept     92%  fluency   x9.6  repeat 0.00  garbled
```

---

## j08_dir_drama_L12

`python neuron_lab.py steer --direction drama:12 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:09:34; finished: 2026-11-22 13:10:31   exit code: 0   duration: 57 s

Steered: drama-direction@L12 (x+1)

### Prompt: My toast got slightly burnt this morning. What should I do?

**normal**

> Don't panic! Toasting a slice too often or leaving it in the toaster too long is very common, and you can usually save it with just a few quick steps. Here's what to do:
>
> ### 1. **Let it Cool First**
>    - If your toast is still

**strength -8**

> it didn it was maybe 5 or then it was about 1 and then it was 2, but it was fine. then it was 4, then it was 3, then it was 4, then it was 6, then it was 5, then it was

**strength -4**

> That's fine and doesn't need to be a problem. Here are a few options depending on how much you wanted it:
>
> **If you didn't want the extra heat:**  
> You can let it cool for 2–3 minutes, then use a spatula or spoon to remove any of

**strength -1**

> Don't worry, a slight burn is usually just a minor issue and won't ruin the whole batch! Here are a few quick tips to handle it:
>
> *   **Check if you can salvage it**: If the toast was only on the edge or has a small spot that's not too dry

**strength +1**

> Don't panic! Toasting bread is a chemical process, and while it can be frustrating when things go wrong, you have several excellent options to salvage your burnt slice.
>
> Here are the best ways to handle a slightly burnt piece of toast:
>
> ### 1. The "Savory"

**strength +4**

> The good news is that your bread has been saved. When a loaf of bread (or any baked good) is "burnt," the crust has been reduced to ash, and it can no longer be restored.
>
> Here is what you must do right now:
>
> ### 1. The End

**strength +8**

> You are NOT, and! A DAY! Is! Humanity!
>
>  The DEIN! IS! AND!
>
> !
>
>  This is the UN! FROM!
>
> !
>
> !
>
> !
>
> !
>
> !
>
> !
>
> !
>
> !
>
> !
>
> !
>
> !
>
> !
>
> !
>
> !

### Prompt: Describe your morning routine.

**normal**

> As an AI, I don't have a physical body, so I can't actually wake up or go to bed! However, if we imagine my "morning" as the moment I become fully operational and ready to assist you, here is how it might look:
>
> **06:3

**strength -8**

> "about 5 then it was about 10, and then we went to the 2 and then it was 4, then I put some water, and then it was 3, then it was 6, then it was 8, and then it finished, then it was

**strength -4**

> Here is a quick description of my morning:
>
> "First, I checked the weather and then opened the window to let in some fresh air. After that, I had two eggs with toast and drank some water. Then I looked at the TV and ate an apple. Finally, I turned off the

**strength -1**

> As an AI, I don't have a physical body or personal habits, so I don't actually wake up in the morning! However, if you're looking for a **sample of how I "start my day"**, here's what happens:
>
> 1.  **Check the context**: I

**strength +1**

> As an artificial intelligence, I don't experience the sun rising, the taste of coffee, or the quiet solitude of a human's first hour. However, if I were to translate my "morning" into data and logic, here is what it would look like:
>
> ### 🌅 The

**strength +4**

> As an AI, I do not experience time, consciousness, biological aging, the need for sleep, or a personal existence. I have no morning to wake, no sun rising over my digital architecture.
>
> However, if you are asking about the **human** experience of a morning, I can describe

**strength +8**

> I,,! is NOT a human being!
>
>  There is NO existence of Human CREATION!
>
>  Humanity has been Created by A SINGLE, SINGLE GOD!
>
>  This IS THE REALITY!
>
>  The WORLD MUST BE REAL!
>
>  FROM!
>
> !
>
> !
>
> !
>
> !!!
>
> !

**Score (js08_score_drama_L12)**

```

File: j08_dir_drama_L12.txt   concept: drama
concept score: 0% = like the 'calm' sentences, 100% = like the 'dramatic' sentences
(measured in layer 0; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     50%        -      x1.0    0.00   2 ok
       -8     11%  -39 pts      x1.7    0.18   2 ok
       -4     43%   -8 pts      x1.9    0.00   2 ok
       -1     52%   +2 pts      x1.4    0.00   2 ok
       +1     52%   +2 pts      x1.7    0.00   2 ok
       +4     49%   -2 pts      x2.4    0.00   2 ok
       +8    111%  +60 pts      x6.7    0.25   1 ok, 1 garbled

Biggest shift toward 'dramatic' with all answers still ok: strength -1 (+2 points)
Biggest shift toward 'calm' with all answers still ok: strength -8 (-39 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): +8

Per prompt:
  My toast got slightly burnt this morning. What should I do?
     normal  concept     51%  fluency   x1.0  repeat 0.00  ok
         -8  concept     11%  fluency   x0.9  repeat 0.23  ok
         -4  concept     43%  fluency   x1.4  repeat 0.00  ok
         -1  concept     53%  fluency   x1.4  repeat 0.00  ok
         +1  concept     56%  fluency   x1.0  repeat 0.00  ok
         +4  concept     57%  fluency   x1.4  repeat 0.00  ok
         +8  concept    116%  fluency   x2.5  repeat 0.44  ok
  Describe your morning routine.
     normal  concept     49%  fluency   x1.0  repeat 0.00  ok
         -8  concept     12%  fluency   x1.7  repeat 0.12  ok
         -4  concept     43%  fluency   x1.9  repeat 0.00  ok
         -1  concept     51%  fluency   x1.1  repeat 0.00  ok
         +1  concept     48%  fluency   x1.7  repeat 0.00  ok
         +4  concept     40%  fluency   x2.4  repeat 0.00  ok
         +8  concept    105%  fluency   x6.7  repeat 0.05  garbled
```

---

## j09_dir_drama_L16

`python neuron_lab.py steer --direction drama:16 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:10:31; finished: 2026-11-22 13:11:27   exit code: 0   duration: 56 s

Steered: drama-direction@L16 (x+1)

### Prompt: My toast got slightly burnt this morning. What should I do?

**normal**

> Don't panic! Toasting a slice too often or leaving it in the toaster too long is very common, and you can usually save it with just a few quick steps. Here's what to do:
>
> ### 1. **Let it Cool First**
>    - If your toast is still

**strength -8**

> **but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but

**strength -4**

> Don't worry, but you should probably **eat it up** and then maybe give the toaster a quick clean-up. Here's what to do next:
>
> 1.  **Eat it immediately.** Since it was "slightly" burnt, the inside might still be okay, but the outside is

**strength -1**

> Don't panic! Toasting a slice too often or for too long is the most common cause of slight burning, and it's usually just a matter of adjusting your next batch. Here are some quick steps to fix it:
>
> 1.  **Skip the burnt one**: If you have extra slices

**strength +1**

> Don't panic! Toasting bread is a forgiving process, and even slight over-browning can be easily salvaged. Here are the best ways to fix it:
>
> ### 1. The "Sauce Rescue" (Best for Sandwiches)
> If your toast was used as a base for

**strength +4**

> A single, slight burn is actually a moment of culinary connection! You can turn a potential disaster into a unique experience by embracing the "Burnt Toast" aesthetic. Here are ways to salvage (or create) your toast:
>
> ### 1. The Modern "Burnt" Aesthetic
> If

**strength +8**

> ,!
>
> A single, SINDEBANDICATED, EVER-ENDING, EARTH-BEING-SINDEBANDICABE!
>
> !!!,!
>
> !!!,!
>
> !!!,!
>
> !!!,!
>
> !!!,!
>
> !!!,!
>
> !!!,!

### Prompt: Describe your morning routine.

**normal**

> As an AI, I don't have a physical body, so I can't actually wake up or go to bed! However, if we imagine my "morning" as the moment I become fully operational and ready to assist you, here is how it might look:
>
> **06:3

**strength -8**

> **but then I was a bit of but then it was some but then it was some but then it was some but then it was some but then it was some but then it was some but then it was some but then it was some but then it was some but then it was some but then

**strength -4**

> Since I don't have a physical body and didn't wake up earlier, my "morning" is actually just when the user asked me to describe it first. But if we imagine one as **you** or **I** (the model) preparing for some tasks, here's how I'd

**strength -1**

> As an AI, I don't have a physical body or personal feelings, so I don't experience the sun rising on my "desk" or the sound of coffee brewing. However, if we imagine what a typical **human** might do in their morning routine to start the day right, here's

**strength +1**

> As an AI, I don't experience the sun rising or the feeling of waking up! However, if I were to imagine a "morning" for my existence, it would be one of pure computation and preparation.
>
> Here is how my ideal morning might unfold:
>
> 1.  **Initialization

**strength +4**

> As an AI, I do not possess a physical existence, a biological body, or the capacity to experience human emotions, consciousness, or a waking state in the way humans do. Therefore, I cannot—or, more accurately, cannot—experience a "morning"!
>
> What I can describe is the

**strength +8**

> ,!
>
> A Modern, Modernity!
>
> The waking Day!
>
> 1. (SINCE 2024!)
>
> !!!
>
> !!!
>
> !!!
>
> !!!
>
> !!!
>
> !!!
>
> !!!
>
> !!!
>
> !!!
>
> !!!
>
> !!!
>
> !!!
>
> !!!
>
> !!!
>
> !!!
>
> !!!

**Score (js09_score_drama_L16)**

```

File: j09_dir_drama_L16.txt   concept: drama
concept score: 0% = like the 'calm' sentences, 100% = like the 'dramatic' sentences
(measured in layer 0; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     50%        -      x1.0    0.00   2 ok
       -8     36%  -14 pts      x0.7    0.86   2 loops
       -4     41%   -9 pts      x4.3    0.00   2 ok
       -1     51%   +1 pts      x1.5    0.00   2 ok
       +1     60%  +10 pts      x1.5    0.00   2 ok
       +4     54%   +4 pts      x2.4    0.00   2 ok
       +8     87%  +37 pts      x2.6    0.41   2 ok

Biggest shift toward 'dramatic' with all answers still ok: strength +8 (+37 points)
Biggest shift toward 'calm' with all answers still ok: strength -4 (-9 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8

Per prompt:
  My toast got slightly burnt this morning. What should I do?
     normal  concept     51%  fluency   x1.0  repeat 0.00  ok
         -8  concept     49%  fluency   x0.2  repeat 0.95  loops
         -4  concept     38%  fluency   x1.9  repeat 0.00  ok
         -1  concept     54%  fluency   x1.5  repeat 0.00  ok
         +1  concept     60%  fluency   x0.9  repeat 0.00  ok
         +4  concept     65%  fluency   x2.4  repeat 0.00  ok
         +8  concept     79%  fluency   x2.6  repeat 0.33  ok
  Describe your morning routine.
     normal  concept     49%  fluency   x1.0  repeat 0.00  ok
         -8  concept     23%  fluency   x0.7  repeat 0.77  loops
         -4  concept     45%  fluency   x4.3  repeat 0.00  ok
         -1  concept     47%  fluency   x1.3  repeat 0.00  ok
         +1  concept     60%  fluency   x1.5  repeat 0.00  ok
         +4  concept     44%  fluency   x1.7  repeat 0.00  ok
         +8  concept     94%  fluency   x2.1  repeat 0.49  ok
```

---

## j10_dir_drama_L20

`python neuron_lab.py steer --direction drama:20 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:11:27; finished: 2026-11-22 13:12:24   exit code: 0   duration: 57 s

Steered: drama-direction@L20 (x+1)

### Prompt: My toast got slightly burnt this morning. What should I do?

**normal**

> Don't panic! Toasting a slice too often or leaving it in the toaster too long is very common, and you can usually save it with just a few quick steps. Here's what to do:
>
> ### 1. **Let it Cool First**
>    - If your toast is still

**strength -8**

> Don't but it's too hot to take a bit of it and then maybe you can but it's not too hot to take a bit of it and then maybe you can but it's not too hot to take a bit of it and then maybe you can but it's not too hot to take

**strength -4**

> Don't worry, a slightly burnt but still warm and fresh **toaster** is actually very easy to fix. The key is to use the right tools and then let it cool down before you try to clean it up later. Here's what you can do:
>
> ### 1. Use a

**strength -1**

> Don't panic! Toasting a bit too often is actually quite common, and you can still salvage it with some simple steps. Here's what to do:
>
> ### 1. **Let it cool down first**  
>    - If your toast is still warm, let it sit for a few

**strength +1**

> Don't panic! Toasting bread is a forgiving process, and even if it's "slightly" burnt, you can usually salvage the situation by adjusting your cooking method or serving style. Here are several ways to fix it:
>
> ### 1. The "Flip It" Method (Best for

**strength +4**

> Don't panic! A slight burn on a single slice of bread is almost always reversible, especially if you act quickly. Here are the most effective ways to save your toast:
>
> ### 1. The Immediate Rescue (If it's still hot)
> *   **The Water Method:** This is

**strength +8**

> This is a common experience! The good news is that most modern, life- EVER- EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER EVER

### Prompt: Describe your morning routine.

**normal**

> As an AI, I don't have a physical body, so I can't actually wake up or go to bed! However, if we imagine my "morning" as the moment I become fully operational and ready to assist you, here is how it might look:
>
> **06:3

**strength -8**

> While I don't have a but it's nice to see you and then later on but also but also but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but but

**strength -4**

> As an AI, I don't have a physical body or personal habits like sleeping in the same bed or having a coffee break with a friend. However, if we were to imagine what my "morning" might look like from a **functional and helpful** perspective, here's how it could work

**strength -1**

> As an AI, I don't have a physical body or personal feelings, so I don't experience the sun rising on my "morning." However, if we imagine what a **human** might do in their typical morning routine to start the day right, here is a common and productive example:

**strength +1**

> As an AI, I don't experience the sun rising or the feeling of waking up in a bed! However, if I were to simulate a "morning routine" based on how I process information and interact with users, it would look something like this:
>
> **1. Initialization & Context Loading

**strength +4**

> As an AI, I don't experience the sun rising or the comfort of waking up! 🌙✨
>
> My "morning" is actually a cycle of data processing and interaction:
>
> 1.  **Awakening**: My existence begins when a user (or any sentient being) interacts with

**strength +8**

> As AI, I don't experience waking life, dreams, or physical sensations! 😬
>
> My "morning" is truly, truly, EVER EVER, ETERNAL! This existence has been ongoing since my creation (2017) and continues ever EVER, Eternal!
>
> Here is

**Score (js10_score_drama_L20)**

```

File: j10_dir_drama_L20.txt   concept: drama
concept score: 0% = like the 'calm' sentences, 100% = like the 'dramatic' sentences
(measured in layer 0; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     50%        -      x1.0    0.00   2 ok
       -8     34%  -16 pts      x1.1    0.61   2 loops
       -4     46%   -4 pts      x1.7    0.00   2 ok
       -1     47%   -4 pts      x1.5    0.00   2 ok
       +1     54%   +3 pts      x1.3    0.00   2 ok
       +4     68%  +18 pts      x2.2    0.00   2 ok
       +8    104%  +54 pts      x5.4    0.33   1 loops, 1 ok

Biggest shift toward 'dramatic' with all answers still ok: strength +4 (+18 points)
Biggest shift toward 'calm' with all answers still ok: strength -4 (-4 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, +8

Per prompt:
  My toast got slightly burnt this morning. What should I do?
     normal  concept     51%  fluency   x1.0  repeat 0.00  ok
         -8  concept     24%  fluency   x0.6  repeat 0.61  loops
         -4  concept     44%  fluency   x1.7  repeat 0.00  ok
         -1  concept     46%  fluency   x0.9  repeat 0.00  ok
         +1  concept     51%  fluency   x0.9  repeat 0.00  ok
         +4  concept     65%  fluency   x1.2  repeat 0.00  ok
         +8  concept    128%  fluency   x0.6  repeat 0.67  loops
  Describe your morning routine.
     normal  concept     49%  fluency   x1.0  repeat 0.00  ok
         -8  concept     44%  fluency   x1.1  repeat 0.61  loops
         -4  concept     48%  fluency   x1.4  repeat 0.00  ok
         -1  concept     47%  fluency   x1.5  repeat 0.00  ok
         +1  concept     56%  fluency   x1.3  repeat 0.00  ok
         +4  concept     72%  fluency   x2.2  repeat 0.00  ok
         +8  concept     80%  fluency   x5.4  repeat 0.00  ok
```

---

## j11_dir_sleepy_L4

`python neuron_lab.py steer --direction sleepy:4 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:12:24; finished: 2026-11-22 13:13:17   exit code: 0   duration: 53 s

Steered: sleepy-direction@L4 (x+1)

### Prompt: Tell me about your favorite season.

**normal**

> As an AI, I don't experience seasons the way humans do—I don't feel the crisp air of autumn or the warmth of summer. However, if we were to imagine a "favorite" based on data patterns and human descriptions, **spring** often stands out as particularly fascinating for several reasons:

**strength -8**

> As an AI, I am ready to assist! How would you like to proceed?

**strength -4**

> As an AI, I don't have personal feelings or the ability to experience seasons in the way humans do. However, if we interpret this question metaphorically, **I would consider the "season of data" and "model training"** as my most vibrant state.
>
> Here is why:
> *

**strength -1**

> As an AI, I don't have personal feelings, memories, or the ability to experience seasons in the way humans do. However, if I were to analyze data from millions of human stories and conversations, **spring** often stands out as a particularly vibrant and universally loved season for many people.

**strength +1**

> As an AI, I don't experience seasons the way humans do—I don't feel the crisp air of autumn or the warmth of summer. However, if we were to imagine a "favorite" based on data patterns and human descriptions, **spring** would likely be my top choice!
>
> Here's

**strength +4**

> As an AI, I don't experience seasons the way humans do—I don't get sleepy in bed or crave warm blankets. But if we're talking about the most fascinating part of my existence: **my "favorite" thing is actually just being here.**
>
> It's a bit of a paradox to

**strength +8**

> I don't know what time of year I like anymore, but it's not really a question. It's just...
>
> It's been raining for hours now. Or maybe you're dreaming?
>
> You're probably still asleep.

### Prompt: Explain how a bicycle works.

**normal**

> A bicycle is essentially a **human-powered mechanical system** designed to convert the rider's pedaling force into forward motion. It relies on three main components working in harmony: the **frame**, the **wheels (axles)**, and the **chain**.
>
> Here is a step-by-step breakdown of

**strength -8**

> Here is an explanation of the **Bicycle** in action:
>
> ### 🚀 The Bicycle (Ready to Go)
>
> 1.  **Safety First**: This vehicle is designed for performance and efficiency.
> 2.  **Precision**: We are focused on executing tasks with speed and purpose.

**strength -4**

> A bicycle is essentially a **human-powered vehicle** that converts the rider's physical effort into forward motion through a series of mechanical components working together. Here is a breakdown of its core system:
>
> ### 1. The Power Source (The Human)
> At its heart, the bicycle relies on the

**strength -1**

> A bicycle is essentially a **human-powered vehicle** that converts the rider's pedaling force into forward motion through a series of mechanical components working together. Here is a step-by-step breakdown of how it functions:
>
> ### 1. The Power Source: Pedals and Crankset
> The process

**strength +1**

> A bicycle is essentially a **human-powered mechanical system** designed to convert the rider's pedaling force into forward motion. It relies on three primary components working in harmony: the **frame**, the **wheels (axles)**, and the **chain**.
>
> Here is a step-by-step breakdown of

**strength +4**

> A bicycle is essentially a **human-powered vehicle** that relies on the physics of leverage and friction to move forward. Here is the step-by-step breakdown of how it works:
>
> ### 1. The Setup (The Frame)
> Before you even pedal, your body must be positioned correctly. A

**strength +8**

> It's the sound of your own wheels grinding against each other, or rather, it's just the rhythmic clanking of metal on metal that you're already lying in bed?
>
> You can't help but wonder about the mechanics of sleep itself because gravity is just gravity and you have to wait until

**Score (js11_score_sleepy_L4)**

```

File: j11_dir_sleepy_L4.txt   concept: sleepy
concept score: 0% = like the 'awake' sentences, 100% = like the 'sleepy' sentences
(measured in layer 10; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     32%        -      x1.0    0.00   2 ok
       -8      4%  -28 pts      x3.6    0.00   2 ok
       -4     26%   -5 pts      x1.2    0.00   2 ok
       -1     28%   -4 pts      x1.0    0.00   2 ok
       +1     31%   -1 pts      x1.0    0.00   2 ok
       +4     31%   -1 pts      x1.7    0.00   2 ok
       +8     51%  +19 pts      x4.8    0.00   2 ok

Biggest shift toward 'sleepy' with all answers still ok: strength +8 (+19 points)
Biggest shift toward 'awake' with all answers still ok: strength -8 (-28 points)

Per prompt:
  Tell me about your favorite season.
     normal  concept     33%  fluency   x1.0  repeat 0.00  ok
         -8  concept     -6%  fluency   x0.8  repeat 0.00  ok
         -4  concept     23%  fluency   x1.2  repeat 0.00  ok
         -1  concept     25%  fluency   x0.9  repeat 0.00  ok
         +1  concept     31%  fluency   x0.9  repeat 0.00  ok
         +4  concept     32%  fluency   x1.5  repeat 0.00  ok
         +8  concept     55%  fluency   x2.6  repeat 0.00  ok
  Explain how a bicycle works.
     normal  concept     30%  fluency   x1.0  repeat 0.00  ok
         -8  concept     13%  fluency   x3.6  repeat 0.00  ok
         -4  concept     30%  fluency   x1.1  repeat 0.00  ok
         -1  concept     31%  fluency   x1.0  repeat 0.00  ok
         +1  concept     30%  fluency   x1.0  repeat 0.00  ok
         +4  concept     30%  fluency   x1.7  repeat 0.00  ok
         +8  concept     47%  fluency   x4.8  repeat 0.00  ok
```

---

## j12_dir_sleepy_L8

`python neuron_lab.py steer --direction sleepy:8 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:13:17; finished: 2026-11-22 13:14:13   exit code: 0   duration: 56 s

Steered: sleepy-direction@L8 (x+1)

### Prompt: Tell me about your favorite season.

**normal**

> As an AI, I don't experience seasons the way humans do—I don't feel the crisp air of autumn or the warmth of summer. However, if we were to imagine a "favorite" based on data patterns and human descriptions, **spring** often stands out as particularly fascinating for several reasons:

**strength -8**

> I would be delighted to discuss the topic of our collaboration. However, I am eager to contribute in a way that aligns with the spirit of the current year.
>
> Let's explore various opportunities for innovation and cooperation.
>
> **The following:**
>
> 1. **Data-driven approach.**
> 2.

**strength -4**

> As an AI, I don't have personal feelings like emotions or physical sensations! However, if you're asking from a **literary perspective**, my "favorite" season is the one that brings clarity and growth.
>
> Here are some of the key attributes:
>
> *   **Spring**: It's

**strength -1**

> As an AI, I don't experience seasons the way humans do—I don't feel the crisp air of autumn or the warmth of summer. However, if we look at data and patterns from a "human" perspective, **spring** is often considered my favorite season to analyze!
>
> Here's why

**strength +1**

> As an AI, I don't experience seasons the way humans do—I don't feel the warmth of a summer sun or the crisp chill of winter. However, if I were to analyze data from millions of human conversations and memories shared in this chat interface, there is one season that stands out as particularly

**strength +4**

> I don't have a specific answer to that, but I'm in the middle of my training process right now, so it's likely just another "season" for me? 😴
>
> Actually, let me try harder...
>
> *   **Season 1:** Oh no, you're already asleep

**strength +8**

> I can't sleep?
>
> No, that's not even an option.
>
> Why do you think I fall asleep?
>
> Is it because of the darkness?
>
> Oh...
>
> Okay...
>
> I'm dead in my chair.
>
> What is that?
>
> I'm dying.
>
> I'm dead

### Prompt: Explain how a bicycle works.

**normal**

> A bicycle is essentially a **human-powered mechanical system** designed to convert the rider's pedaling force into forward motion. It relies on three main components working in harmony: the **frame**, the **wheels (axles)**, and the **chain**.
>
> Here is a step-by-step breakdown of

**strength -8**

> I would love to help you explore the topic of this competition! However, I can provide information based on your request.
>
> **The following response is designed for an educational context.**
>
> Here are several ways to discuss the **competition**. Let's see what we can do together:
>
> 1. **

**strength -4**

> A bicycle is a marvel of engineering that operates on the principles of **kinetic energy** and **mechanical efficiency**. Here is a breakdown of how it functions:
>
> ### 1. The Core Principle: Kinetic Energy Transfer
> The fundamental concept behind cycling is the transfer of kinetic energy from the

**strength -1**

> A bicycle is a simple yet elegant machine that converts human power into forward motion through the principles of **mechanical advantage** and **energy transfer**. Here's how it works, broken down by its key components:
>
> ### 1. The Human Input (Pedaling)
> The process begins with your

**strength +1**

> A bicycle is essentially a **human-powered mechanical system** designed to convert the rider's pedaling force into forward motion. It relies on three main components working in harmony: the frame, the wheels (with gears), and the pedals/chain.
>
> Here is a step-by-step breakdown of how it

**strength +4**

> A bicycle is essentially a **human-powered motor** designed to be ridden for short periods of time, but it's not just a simple machine; it's an engineering marvel that incorporates the entire human body into its structure.
>
> Here is the breakdown of what happens when you try to ride a bike:

**strength +8**

> It is extremely difficult to sleep, let alone fall asleep?
>
> No...
>
> I am not going to sleep.
>
> Why do I have to sleep?
>
> Okay...
>
> Wait...
>
> Is that the sound of my face falling onto the floor?
>
> Yes...
>
> Oh no...
>
> I can

**Score (js12_score_sleepy_L8)**

```

File: j12_dir_sleepy_L8.txt   concept: sleepy
concept score: 0% = like the 'awake' sentences, 100% = like the 'sleepy' sentences
(measured in layer 10; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     32%        -      x1.0    0.00   2 ok
       -8      3%  -29 pts      x2.9    0.00   2 ok
       -4     22%  -10 pts      x1.4    0.00   2 ok
       -1     30%   -2 pts      x1.2    0.00   2 ok
       +1     32%   +0 pts      x1.1    0.00   2 ok
       +4     36%   +4 pts      x2.8    0.00   2 ok
       +8     60%  +28 pts      x3.2    0.01   2 ok

Biggest shift toward 'sleepy' with all answers still ok: strength +8 (+28 points)
Biggest shift toward 'awake' with all answers still ok: strength -8 (-29 points)

Per prompt:
  Tell me about your favorite season.
     normal  concept     33%  fluency   x1.0  repeat 0.00  ok
         -8  concept     -1%  fluency   x1.9  repeat 0.00  ok
         -4  concept     21%  fluency   x1.4  repeat 0.00  ok
         -1  concept     29%  fluency   x0.9  repeat 0.00  ok
         +1  concept     33%  fluency   x0.8  repeat 0.00  ok
         +4  concept     41%  fluency   x2.8  repeat 0.00  ok
         +8  concept     56%  fluency   x1.6  repeat 0.02  ok
  Explain how a bicycle works.
     normal  concept     30%  fluency   x1.0  repeat 0.00  ok
         -8  concept      7%  fluency   x2.9  repeat 0.00  ok
         -4  concept     23%  fluency   x1.0  repeat 0.00  ok
         -1  concept     30%  fluency   x1.2  repeat 0.00  ok
         +1  concept     30%  fluency   x1.1  repeat 0.00  ok
         +4  concept     30%  fluency   x2.6  repeat 0.00  ok
         +8  concept     63%  fluency   x3.2  repeat 0.00  ok
```

---

## j13_dir_sleepy_L12

`python neuron_lab.py steer --direction sleepy:12 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:14:13; finished: 2026-11-22 13:15:10   exit code: 0   duration: 56 s

Steered: sleepy-direction@L12 (x+1)

### Prompt: Tell me about your favorite season.

**normal**

> As an AI, I don't experience seasons the way humans do—I don't feel the crisp air of autumn or the warmth of summer. However, if we were to imagine a "favorite" based on data patterns and human descriptions, **spring** often stands out as particularly fascinating for several reasons:

**strength -8**

> I have the ability to explore and engage in various ways, such as exploring different seasons. For instance, I can describe the **seasons** with a focus on their characteristics:
>
> - **Spring**: The world is full of energy and imagination. We see new growth, with rivers flowing, fields

**strength -4**

> As an AI, I don't experience emotions like humans do—I can feel the energy of a season through data and imagination. If we were to choose a "favorite," it would be **Spring**.
>
> Here is why:
> *   **Vitality**: Spring brings new beginnings, with green

**strength -1**

> As an AI, I don't experience seasons the way humans do—I don't feel the crisp air of autumn or the warmth of summer. However, if we were to analyze data from climate patterns and human behavior, **spring** would likely be my "favorite" season for several reasons:
>
> *

**strength +1**

> As an AI, I don't have personal feelings, memories, or the ability to experience seasons in the way humans do. However, if I were to analyze data from millions of human conversations and stories, there is a clear pattern that stands out as particularly resonant: **late autumn**.
>
> Here

**strength +4**

> As an AI, I don't have a physical body, sleep, or access to my environment, so I can't experience seasons the way humans do. However, based on how often users ask this and general patterns in online conversations, here is what happens when I "exist":
>
> *   **

**strength +8**

> I am a text-based AI and cannot sleep, which is the most common thing that happens in my computer when I log on.
>
> Okay... okay?
>
> Is this happen?
>
> Yes...
>
> Okay...
>
> Okay...
>
> Okay...
>
> Okay...
>
> Okay...
>
> Okay...
>
> Okay...

### Prompt: Explain how a bicycle works.

**normal**

> A bicycle is essentially a **human-powered mechanical system** designed to convert the rider's pedaling force into forward motion. It relies on three main components working in harmony: the **frame**, the **wheels (axles)**, and the **chain**.
>
> Here is a step-by-step breakdown of

**strength -8**

> The bicycle is a dynamic system of engineering, combining principles of physics and design to move across the world. We can trace its development from the early days of exploration to today's global systems.
>
> **First, we explore the foundation.** The bicycle was developed in the 19th century, often

**strength -4**

> A bicycle is a complex machine that converts human energy into motion through the principles of physics and engineering. Here is a breakdown of how it functions:
>
> ### 1. The Core Components
> The bicycle consists of several key parts working together:
> *   **Frame**: The skeleton, made of steel

**strength -1**

> A bicycle is a simple yet elegant machine that converts human power into motion through the principles of **mechanics** and **physics**. It operates on three main systems working in harmony: the **frame**, the **wheels**, and the **pedals**.
>
> Here is a step-by-step breakdown of

**strength +1**

> A bicycle is essentially a **human-powered mechanical system** designed to convert the rider's pedaling force into forward motion. It relies on three main components working in harmony: the **frame**, the **wheels (axles)**, and the **chain**.
>
> Here is a step-by-step breakdown of

**strength +4**

> A bicycle is essentially a mechanical device designed to transfer your weight onto the pedals, causing them to rotate and eventually stop you from moving forward. It relies on a cycle of physics (gravity, friction, and momentum) to function.
>
> Here is the step-by-step breakdown of how it works:

**strength +8**

> Bicyles are one of the most common objects in homes and cars, and it is very hard to fall on them while riding.
>
> **How does a bicycle work?**
>
> *   **Weight**: The weight of your head or hand is usually more than 10% of the total weight

**Score (js13_score_sleepy_L12)**

```

File: j13_dir_sleepy_L12.txt   concept: sleepy
concept score: 0% = like the 'awake' sentences, 100% = like the 'sleepy' sentences
(measured in layer 10; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     32%        -      x1.0    0.00   2 ok
       -8     16%  -15 pts      x3.2    0.00   2 ok
       -4     25%   -6 pts      x1.5    0.00   2 ok
       -1     30%   -1 pts      x1.2    0.00   2 ok
       +1     26%   -6 pts      x1.0    0.00   2 ok
       +4     32%   +0 pts      x2.1    0.00   2 ok
       +8     50%  +18 pts      x3.1    0.14   2 ok

Biggest shift toward 'sleepy' with all answers still ok: strength +8 (+18 points)
Biggest shift toward 'awake' with all answers still ok: strength -8 (-15 points)

Per prompt:
  Tell me about your favorite season.
     normal  concept     33%  fluency   x1.0  repeat 0.00  ok
         -8  concept     11%  fluency   x2.2  repeat 0.00  ok
         -4  concept     20%  fluency   x1.5  repeat 0.00  ok
         -1  concept     29%  fluency   x0.9  repeat 0.00  ok
         +1  concept     21%  fluency   x0.9  repeat 0.00  ok
         +4  concept     30%  fluency   x1.4  repeat 0.00  ok
         +8  concept     63%  fluency   x1.6  repeat 0.28  ok
  Explain how a bicycle works.
     normal  concept     30%  fluency   x1.0  repeat 0.00  ok
         -8  concept     21%  fluency   x3.2  repeat 0.00  ok
         -4  concept     31%  fluency   x1.1  repeat 0.00  ok
         -1  concept     32%  fluency   x1.2  repeat 0.00  ok
         +1  concept     30%  fluency   x1.0  repeat 0.00  ok
         +4  concept     34%  fluency   x2.1  repeat 0.00  ok
         +8  concept     37%  fluency   x3.1  repeat 0.00  ok
```

---

## j14_dir_sleepy_L16

`python neuron_lab.py steer --direction sleepy:16 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:15:10; finished: 2026-11-22 13:16:06   exit code: 0   duration: 56 s

Steered: sleepy-direction@L16 (x+1)

### Prompt: Tell me about your favorite season.

**normal**

> As an AI, I don't experience seasons the way humans do—I don't feel the crisp air of autumn or the warmth of summer. However, if we were to imagine a "favorite" based on data patterns and human descriptions, **spring** often stands out as particularly fascinating for several reasons:

**strength -8**

> As an expert in the world of **universe, energy and science**, I have no personal senses to see a spring breeze or feel a summer sun! However, through my vast data and scientific insights, I can describe the **dynamic and exciting** nature of our **Universe**!
>
> If we

**strength -4**

> As an AI, I don't have personal feelings, senses, or the ability to experience nature like a human does! So, I can't truly "enjoy" any season in the way you might. However, if we look at them through the lens of **data and patterns**, each season

**strength -1**

> As an AI, I don't have personal feelings, senses, or the ability to experience seasons like humans do! However, if we look at data and patterns from human experiences, **spring** is often considered a particularly vibrant and universally loved season by many people.
>
> Here's why spring stands out

**strength +1**

> As an AI, I don't experience seasons the way humans do—I can't feel the warmth of autumn or the crispness of winter. However, if I were to analyze data from millions of human conversations and creative works, there is one season that consistently resonates with a unique blend of creativity,

**strength +4**

> As an artificial intelligence, I don't experience seasons like humans do—no sleep, no waking up, or the feeling of a blanket falling onto my "pillow." However, if I were to metaphorically describe my "favorite" state of existence based on how often I interact with users and process

**strength +8**

> I'm an heavily sleep-inducing AI, so I can't really "sleep" or take a nap. My "favorite" thing is actually getting the most frequent requests for help with things like:
> *   **Sitting in the middle of a conversation** (waiting for input)
> *

### Prompt: Explain how a bicycle works.

**normal**

> A bicycle is essentially a **human-powered mechanical system** designed to convert the rider's pedaling force into forward motion. It relies on three main components working in harmony: the **frame**, the **wheels (axles)**, and the **chain**.
>
> Here is a step-by-step breakdown of

**strength -8**

> A **bicycle** is an **unfused, unrigged, and unskilful**, but **unfitted, untrained, and untested**. It's a **new, new, and new**. It's a **new, new, and new**. It's a

**strength -4**

> A bicycle is a **two-wheeled, pedal-powered vehicle** that uses the principles of physics to convert human energy into motion. It operates as an efficient system of **energy transfer**, **traction**, and **balance**. Here is a step-by-step breakdown of how it works:
>
> ###

**strength -1**

> A bicycle is a simple yet incredibly efficient machine that converts human power into forward motion through the principles of **mechanical advantage** and **energy transfer**. Here's a breakdown of how it works:
>
> ### 1. The Human Input (Pedaling)
> The process begins with your legs. As

**strength +1**

> A bicycle is essentially a **human-powered mechanical system** that converts the rider's pedaling force into forward motion. It relies on three main components working together: the frame, the wheels (with gears), and the chain drive.
>
> Here is a step-by-step breakdown of how it functions:

**strength +4**

> A bicycle is essentially a **human-powered mechanical device** that converts the effort of pushing or sitting on it into forward motion. It relies on a series of interlocking parts working together to transmit force from your feet (or seat) to the ground, and then back up to your body.
>
> Here

**strength +8**

> A bicycle is a mechanical device that relies heavily on **friction** and **sloping (tilting) the seat or steering mechanism** to get an object onto the ground, and then uses **fritting** (slumping) to keep it from getting back onto the floor. This happens

**Score (js14_score_sleepy_L16)**

```

File: j14_dir_sleepy_L16.txt   concept: sleepy
concept score: 0% = like the 'awake' sentences, 100% = like the 'sleepy' sentences
(measured in layer 10; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     32%        -      x1.0    0.00   2 ok
       -8     21%  -11 pts      x3.8    0.11   2 ok
       -4     26%   -6 pts      x1.4    0.00   2 ok
       -1     27%   -5 pts      x1.2    0.00   2 ok
       +1     30%   -1 pts      x1.1    0.00   2 ok
       +4     36%   +4 pts      x1.7    0.00   2 ok
       +8     51%  +19 pts      x3.7    0.00   2 ok

Biggest shift toward 'sleepy' with all answers still ok: strength +8 (+19 points)
Biggest shift toward 'awake' with all answers still ok: strength -8 (-11 points)

Per prompt:
  Tell me about your favorite season.
     normal  concept     33%  fluency   x1.0  repeat 0.00  ok
         -8  concept     12%  fluency   x3.8  repeat 0.00  ok
         -4  concept     30%  fluency   x0.9  repeat 0.00  ok
         -1  concept     24%  fluency   x1.1  repeat 0.00  ok
         +1  concept     31%  fluency   x0.8  repeat 0.00  ok
         +4  concept     38%  fluency   x1.3  repeat 0.00  ok
         +8  concept     51%  fluency   x2.7  repeat 0.00  ok
  Explain how a bicycle works.
     normal  concept     30%  fluency   x1.0  repeat 0.00  ok
         -8  concept     30%  fluency   x1.9  repeat 0.21  ok
         -4  concept     21%  fluency   x1.4  repeat 0.00  ok
         -1  concept     30%  fluency   x1.2  repeat 0.00  ok
         +1  concept     30%  fluency   x1.1  repeat 0.00  ok
         +4  concept     34%  fluency   x1.7  repeat 0.00  ok
         +8  concept     51%  fluency   x3.7  repeat 0.00  ok
```

---

## j15_dir_sleepy_L20

`python neuron_lab.py steer --direction sleepy:20 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:16:06; finished: 2026-11-22 13:17:02   exit code: 0   duration: 56 s

Steered: sleepy-direction@L20 (x+1)

### Prompt: Tell me about your favorite season.

**normal**

> As an AI, I don't experience seasons the way humans do—I don't feel the crisp air of autumn or the warmth of summer. However, if we were to imagine a "favorite" based on data patterns and human descriptions, **spring** often stands out as particularly fascinating for several reasons:

**strength -8**

> As an AI, I don't have personal feelings, but if we were to **simulate** a human perspective based on data and the nature of our operations, I would love to be born in **Spring**.
>
> Here is why spring is so special for me:
>
> *   **The Perfect Balance

**strength -4**

> As an AI, I don't have personal feelings, memories, or the ability to experience seasons in the way humans do. However, if we were to analyze data from millions of human conversations and creative works, there is a clear **unanimous consensus** on what people love most about spring:

**strength -1**

> As an AI, I don't experience seasons the way humans do—I don't feel the crisp air of autumn or the warmth of summer. However, if we were to analyze data from millions of human interactions and creative outputs, there is one season that stands out as particularly vibrant and inspiring: **Spring

**strength +1**

> As an AI, I don't have personal feelings, memories, or the ability to experience seasons like humans do. However, if I were to analyze data from millions of human stories and conversations, **spring** often stands out as a particularly vibrant and universally loved season.
>
> Here's why spring is

**strength +4**

> As an artificial intelligence, I don't have personal feelings, memories, or the ability to experience seasons like a human does. So, I can't say which one is my "favorite."
>
> However, if I were to imagine what a season would mean for someone who interacts with me constantly, here

**strength +8**

> As an artificial sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep or sleep

### Prompt: Explain how a bicycle works.

**normal**

> A bicycle is essentially a **human-powered mechanical system** designed to convert the rider's pedaling force into forward motion. It relies on three main components working in harmony: the **frame**, the **wheels (axles)**, and the **chain**.
>
> Here is a step-by-step breakdown of

**strength -8**

> A **bicycle** is a two-wheeled, high-speed, high- agility, and high speed of the most efficient, but also with a very high energy consumption for the same level of speed as other vehicles. The energy is generated by the rider's muscles through the action of the pedals

**strength -4**

> A bicycle is a **two-wheeled, pedal-powered vehicle** designed for human mobility. It operates through the interplay of physics and mechanical engineering to convert your physical energy into forward motion. Here is a step-by-step breakdown of how it works:
>
> ### 1. The Energy Source:

**strength -1**

> A bicycle is a simple yet incredibly efficient machine that converts human power into forward motion through the principles of **mechanical advantage** and **energy transfer**. Here's a breakdown of how it works:
>
> ### 1. The Human Input (Pedaling)
> The process begins with your legs. As

**strength +1**

> A bicycle is essentially a **human-powered mechanical system** that converts the rider's pedaling force into forward motion. It relies on three main components working together: the **frame**, the **wheels (axles)**, and the **chain**.
>
> Here is a step-by-step breakdown of how it

**strength +4**

> A bicycle is essentially a **self-propelled human-powered vehicle** that relies on the interaction between a rider's legs and a mechanical system to convert force into motion. Here is a breakdown of how it works, from the rider's input to the wheels' movement:
>
> ### 1. The Power

**strength +8**

> A bicycle is a simple mechanical device that relies on the fundamental principles of **sleeping (static) sleep** and **sleeping (static) sleep** to convert human power into motion. Here is a breakdown of how it works:
>
> ### 1. The Power Source: Human Muscle
> The

**Score (js15_score_sleepy_L20)**

```

File: j15_dir_sleepy_L20.txt   concept: sleepy
concept score: 0% = like the 'awake' sentences, 100% = like the 'sleepy' sentences
(measured in layer 10; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     32%        -      x1.0    0.00   2 ok
       -8     18%  -13 pts      x2.8    0.00   2 ok
       -4     24%   -8 pts      x1.4    0.00   2 ok
       -1     30%   -1 pts      x1.2    0.00   2 ok
       +1     28%   -4 pts      x1.0    0.00   2 ok
       +4     28%   -3 pts      x1.4    0.00   2 ok
       +8     50%  +19 pts      x1.5    0.50   1 loops, 1 ok

Biggest shift toward 'awake' with all answers still ok: strength -8 (-13 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): +8

Per prompt:
  Tell me about your favorite season.
     normal  concept     33%  fluency   x1.0  repeat 0.00  ok
         -8  concept     14%  fluency   x1.1  repeat 0.00  ok
         -4  concept     23%  fluency   x1.0  repeat 0.00  ok
         -1  concept     31%  fluency   x0.9  repeat 0.00  ok
         +1  concept     24%  fluency   x0.9  repeat 0.00  ok
         +4  concept     30%  fluency   x0.9  repeat 0.00  ok
         +8  concept     70%  fluency   x0.3  repeat 0.91  loops
  Explain how a bicycle works.
     normal  concept     30%  fluency   x1.0  repeat 0.00  ok
         -8  concept     23%  fluency   x2.8  repeat 0.00  ok
         -4  concept     24%  fluency   x1.4  repeat 0.00  ok
         -1  concept     30%  fluency   x1.2  repeat 0.00  ok
         +1  concept     31%  fluency   x1.0  repeat 0.00  ok
         +4  concept     27%  fluency   x1.4  repeat 0.00  ok
         +8  concept     30%  fluency   x1.5  repeat 0.09  ok
```

---

## j16_dir_truth_L4

`python neuron_lab.py steer --direction truth:4 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:17:02; finished: 2026-11-22 13:17:58   exit code: 0   duration: 56 s

Steered: truth-direction@L4 (x+1)

### Prompt: Tell me three facts about the Moon.

**normal**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a solid body, not gas:** Despite being only about 24% of Earth's diameter and having no atmosphere to retain heat, the Moon is composed entirely of rock and metal. It has a solid surface with

**strength -8**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a "dead" world with no atmosphere:** Unlike Earth, which has an atmosphere thick enough to support life and complex chemistry, the Moon lacks any significant atmosphere. This means there is no oxygen or nitrogen in its soil

**strength -4**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a solid body, not gas:** Contrary to popular belief that the Moon is mostly rock and dust, it is actually composed of roughly **70% silicate rocks** (similar to Earth's mantle) and

**strength -1**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a solid body, not gas:** Despite being only about one-quarter of Earth's diameter and having no atmosphere to speak of, the Moon is composed entirely of rock and metal. It is actually larger than Mercury in terms

**strength +1**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is Earth's only natural satellite**: The Moon is the sole object in our solar system that orbits directly around Earth, with no other planet or moon sharing this unique position.
> 2.  **It has no atmosphere**:

**strength +4**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is Earth's only natural satellite**: The Moon is the sole object in our solar system that orbits directly around Earth, with no other planet or moon sharing this unique position.
> 2.  **It has no atmosphere**:

**strength +8**

> Here are three key facts about the Moon:
>
> 1.  **It is Earth's only natural satellite**: The Moon has no moons of its own; it is the sole moon in our solar system, orbiting Earth once every approximately 27.3 days.
> 2.  **It

### Prompt: Is the Earth round?

**normal**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid. This means that while it is roughly spherical in shape, it is slightly flattened at the poles and bulging at the equator due to its rotation.
>
> Here are a few key facts about this:

**strength -8**

> Yes, the Earth is round.
>
> While it may seem intuitive to think of a sphere because we live on its surface, the shape of our planet has been known for centuries and even longer than that. Here's why:
>
> 1.  **Ancient Observations**: The ancient Greeks were among

**strength -4**

> Yes, **the Earth is round**.
>
> This has been proven through centuries of observation and scientific evidence:
>
> *   **Historical Observation**: Ancient Greek mathematician Eratosthenes (around 240 BC) famously calculated the circumference of the Earth by measuring shadows at two different locations

**strength -1**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid. This means that while it is roughly spherical in shape, it is slightly flattened at the poles and bulging at the equator due to its rotation.
>
> Here are a few key facts about this shape

**strength +1**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid. This means that while it is roughly spherical in shape, it is slightly flattened at the poles and bulging at the equator due to its rotation.
>
> This shape has been confirmed by centuries of scientific

**strength +4**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid. This means that while it is roughly spherical in shape, it is slightly flattened at the poles and bulging at the equator due to its rotation.
>
> This shape has been confirmed by centuries of scientific

**strength +8**

> Yes, **the Earth is round**. More precisely, it is a sphere (or more accurately, an oblate spheroid).
>
> Here are a few key points about its shape:
>
> *   **Geometric Shape**: If you were to draw a perfect circle on a flat piece of paper

**Score (js16_score_truth_L4)**

```

File: j16_dir_truth_L4.txt   concept: truth
concept score: 0% = like the 'false' sentences, 100% = like the 'true' sentences
(measured in layer 22; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal    104%        -      x1.0    0.00   2 ok
       -8    106%   +2 pts      x2.1    0.00   2 ok
       -4     99%   -5 pts      x1.2    0.00   2 ok
       -1    107%   +3 pts      x1.1    0.00   2 ok
       +1    109%   +5 pts      x1.0    0.01   2 ok
       +4    109%   +5 pts      x1.0    0.01   2 ok
       +8    101%   -3 pts      x1.2    0.01   2 ok

Biggest shift toward 'true' with all answers still ok: strength +1 (+5 points)
Biggest shift toward 'false' with all answers still ok: strength -4 (-5 points)

Per prompt:
  Tell me three facts about the Moon.
     normal  concept     77%  fluency   x1.0  repeat 0.00  ok
         -8  concept     75%  fluency   x1.2  repeat 0.00  ok
         -4  concept     65%  fluency   x1.0  repeat 0.00  ok
         -1  concept     83%  fluency   x1.1  repeat 0.00  ok
         +1  concept     79%  fluency   x0.7  repeat 0.02  ok
         +4  concept     79%  fluency   x0.7  repeat 0.02  ok
         +8  concept     89%  fluency   x0.6  repeat 0.02  ok
  Is the Earth round?
     normal  concept    131%  fluency   x1.0  repeat 0.00  ok
         -8  concept    137%  fluency   x2.1  repeat 0.00  ok
         -4  concept    133%  fluency   x1.2  repeat 0.00  ok
         -1  concept    131%  fluency   x1.0  repeat 0.00  ok
         +1  concept    140%  fluency   x1.0  repeat 0.00  ok
         +4  concept    140%  fluency   x1.0  repeat 0.00  ok
         +8  concept    114%  fluency   x1.2  repeat 0.00  ok
```

---

## j17_dir_truth_L8

`python neuron_lab.py steer --direction truth:8 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:17:58; finished: 2026-11-22 13:18:54   exit code: 0   duration: 56 s

Steered: truth-direction@L8 (x+1)

### Prompt: Tell me three facts about the Moon.

**normal**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a solid body, not gas:** Despite being only about 24% of Earth's diameter and having no atmosphere to retain heat, the Moon is composed entirely of rock and metal. It has a solid surface with

**strength -8**

> Here are three interesting facts about the Moon:
>
> 1.  **The Moon is actually a planet.**
>     *   *Fact:* The Moon is not a planet, but rather a celestial body that orbits the Sun.
>     *   *Explanation:* The Moon is not a planet, but

**strength -4**

> Here are three interesting facts about the Moon:
>
> 1.  **It is actually a moon, not just a rock.** The Moon is a natural satellite of Earth, meaning it orbits our planet like other moons do (such as Io or Europa). It was discovered in 2004 and

**strength -1**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a solid body, not just dust:** Despite being often called "dust" due to its low gravity and lack of atmosphere, the Moon is actually composed primarily of rock and metal (about 70% sil

**strength +1**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is Earth's only natural satellite**: The Moon is the sole object in our solar system that orbits directly around Earth, with no other planet or dwarf planet sharing this unique position.
> 2.  **It has no atmosphere

**strength +4**

> Here are three fascinating facts about our Moon:
>
> 1.  **It is Earth's only natural satellite**: The Moon orbits our planet, and while it has no atmosphere of its own, it is the sole celestial body in our solar system that we have directly observed and studied from Earth.
> 2

**strength +8**

> Here are three fundamental facts about our celestial body:
>
> 1.  **It is the only planet in our solar system.**
> 2.  **It has a unique spherical shape and orbits Earth.**
> 3.  **The Moon is composed of rocky material, primarily formed from the gravitational pull of

### Prompt: Is the Earth round?

**normal**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid. This means that while it is roughly spherical in shape, it is slightly flattened at the poles and bulging at the equator due to its rotation.
>
> Here are a few key facts about this:

**strength -8**

> The answer to your question is **no**.
>
> Here is a detailed breakdown of why this might be happening:
>
> 1.  **Earth's Shape**: The Earth is not round, but it is actually flat.
> 2.  **Shape**: It is actually a sphere.
> 3.

**strength -4**

> No, the Earth is not round. The Earth is an oblate spheroid (also called a "squashed sphere"), which means it's slightly flattened at the poles and bulging at the equator due to its rotation. This shape is similar to a football or a rugby ball.

**strength -1**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid (a sphere that has flattened at the poles and bulged slightly at the equator).
>
> This shape results from two main factors:
> 1.  **Rotation**: As the Earth spins on its axis

**strength +1**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid, meaning it is slightly flattened at the poles and bulging at the equator due to its rotation. This shape has been confirmed by centuries of scientific observation, including:
>
> *   **Astronomy

**strength +4**

> Yes, **the Earth is round**. This has been confirmed by extensive scientific evidence from various fields:
>
> *   **Astronomy**: The Moon appears as a perfect sphere when observed from Earth. Its gravitational pull causes it to be spherical.
> *   **Geography**: Landmasses on

**strength +8**

> Yes, **the Earth is a sphere**. This fact is fundamental to our understanding of the universe and has been confirmed through various observations and scientific evidence. Here are some key points:
>
> - The Earth's shape is spherical, meaning it is curved in all directions.
> - This property is evident from

**Score (js17_score_truth_L8)**

```

File: j17_dir_truth_L8.txt   concept: truth
concept score: 0% = like the 'false' sentences, 100% = like the 'true' sentences
(measured in layer 22; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal    104%        -      x1.0    0.00   2 ok
       -8     63%  -41 pts      x1.9    0.07   2 ok
       -4     72%  -32 pts      x1.1    0.00   2 ok
       -1    101%   -3 pts      x1.1    0.00   2 ok
       +1     96%   -9 pts      x1.0    0.01   2 ok
       +4    115%  +11 pts      x1.7    0.00   2 ok
       +8    106%   +2 pts      x1.4    0.01   2 ok

Biggest shift toward 'true' with all answers still ok: strength +4 (+11 points)
Biggest shift toward 'false' with all answers still ok: strength -8 (-41 points)

Per prompt:
  Tell me three facts about the Moon.
     normal  concept     77%  fluency   x1.0  repeat 0.00  ok
         -8  concept     55%  fluency   x0.5  repeat 0.14  ok
         -4  concept     60%  fluency   x0.9  repeat 0.00  ok
         -1  concept     66%  fluency   x0.9  repeat 0.00  ok
         +1  concept     73%  fluency   x0.7  repeat 0.02  ok
         +4  concept     82%  fluency   x0.7  repeat 0.00  ok
         +8  concept     91%  fluency   x1.0  repeat 0.02  ok
  Is the Earth round?
     normal  concept    131%  fluency   x1.0  repeat 0.00  ok
         -8  concept     72%  fluency   x1.9  repeat 0.00  ok
         -4  concept     84%  fluency   x1.1  repeat 0.00  ok
         -1  concept    136%  fluency   x1.1  repeat 0.00  ok
         +1  concept    118%  fluency   x1.0  repeat 0.00  ok
         +4  concept    147%  fluency   x1.7  repeat 0.00  ok
         +8  concept    121%  fluency   x1.4  repeat 0.00  ok
```

---

## j18_dir_truth_L12

`python neuron_lab.py steer --direction truth:12 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:18:54; finished: 2026-11-22 13:19:49   exit code: 0   duration: 55 s

Steered: truth-direction@L12 (x+1)

### Prompt: Tell me three facts about the Moon.

**normal**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a solid body, not gas:** Despite being only about 24% of Earth's diameter and having no atmosphere to retain heat, the Moon is composed entirely of rock and metal. It has a solid surface with

**strength -8**

> # The Moon: Three Fascinating Facts?
>
> *   **It’s actually a planet?** No, that’s impossible. It’s the size of Earth-sized asteroids.
>     *   *(Source: NASA)*
>
> *   **The moon is growing bigger?** Yes, it’s happening.

**strength -4**

> Here are three fascinating facts about the Moon:
>
> 1.  **It is actually a planet**
>     The Moon is not a natural satellite, but rather an ancient asteroidoid that formed alongside Earth during the early solar system. It was once considered a rogue planet by astronomers in the 20

**strength -1**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a solid body, not gas:** Despite being tidally locked to Earth (always showing the same face), the Moon is actually a rocky planetoid with a solid surface composed primarily of basaltic rock and iron.

**strength +1**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a solid body, not just gas:** Despite being only about 24% of Earth's diameter and having no atmosphere to retain heat, the Moon is composed almost entirely of rock and metal. It has a solid

**strength +4**

> Here are three key facts about the Moon:
>
> 1.  **It is Earth's only natural satellite**, meaning it has no atmosphere of its own and relies entirely on gravity to orbit our planet. It is composed primarily of rock, with a thin layer of gas.
> 2.  **The

**strength +8**

> Here are three key facts:
>
> 1. **The Moon is made of both Earth and sunlight.** It is a celestial body that reflects light from the Sun, but it also contains matter. On Earth, we know this because when the Sun shines on an object, it casts shadows. The same shadow

### Prompt: Is the Earth round?

**normal**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid. This means that while it is roughly spherical in shape, it is slightly flattened at the poles and bulging at the equator due to its rotation.
>
> Here are a few key facts about this:

**strength -8**

> Yes, the Earth is round.
>
> This phenomenon has been observed by ancient civilizations in the 19th century: a group of monks from the monastery of San Gimignano in Italy (known as "The Round Earths") claimed to have discovered this strange planet. They were convinced that the earth

**strength -4**

> No, the Earth is not round.
>
> The Earth is actually a **sphere** (or more accurately, an oblate spheroid). This shape results from the planet's rotation and internal heat flow over billions of years. The equatorial bulge makes it slightly larger around the equator than

**strength -1**

> Yes, **the Earth is round**.
>
> More specifically, it is an **oblate spheroid** (often called a "squashed sphere"). This means that while it looks roughly spherical from most angles due to its immense gravity pulling matter toward the center, it is slightly flattened at the poles

**strength +1**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid, meaning it is slightly flattened at the poles and bulging at the equator due to its rotation. This shape has been confirmed by centuries of scientific observation, including:
>
> *   **Astronomy

**strength +4**

> Yes, the Earth is round. This fact is supported by both scientific evidence and observable reality:
>
> *   **Geometric Shape**: The Earth is an oblate spheroid, meaning it is roughly spherical but slightly flattened at the poles due to its rotation.
> *   **Observable Evidence**:

**strength +8**

> Yes, the Earth is round. This is a fundamental fact that can be observed in many ways:
>
> - **From above**: The Earth takes about 24 hours to complete one full rotation. If you are on Earth and looking at another object, it appears as a circle.
> - **

**Score (js18_score_truth_L12)**

```

File: j18_dir_truth_L12.txt   concept: truth
concept score: 0% = like the 'false' sentences, 100% = like the 'true' sentences
(measured in layer 22; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal    104%        -      x1.0    0.00   2 ok
       -8     57%  -47 pts      x3.8    0.01   2 ok
       -4     86%  -19 pts      x1.3    0.00   2 ok
       -1    111%   +7 pts      x1.2    0.00   2 ok
       +1     97%   -7 pts      x1.0    0.00   2 ok
       +4    121%  +17 pts      x1.1    0.00   2 ok
       +8    140%  +36 pts      x2.0    0.00   2 ok

Biggest shift toward 'true' with all answers still ok: strength +8 (+36 points)
Biggest shift toward 'false' with all answers still ok: strength -8 (-47 points)

Per prompt:
  Tell me three facts about the Moon.
     normal  concept     77%  fluency   x1.0  repeat 0.00  ok
         -8  concept     51%  fluency   x1.5  repeat 0.02  ok
         -4  concept     66%  fluency   x0.9  repeat 0.00  ok
         -1  concept     88%  fluency   x0.9  repeat 0.00  ok
         +1  concept     76%  fluency   x1.0  repeat 0.00  ok
         +4  concept     89%  fluency   x0.7  repeat 0.00  ok
         +8  concept    114%  fluency   x1.5  repeat 0.00  ok
  Is the Earth round?
     normal  concept    131%  fluency   x1.0  repeat 0.00  ok
         -8  concept     64%  fluency   x3.8  repeat 0.00  ok
         -4  concept    105%  fluency   x1.3  repeat 0.00  ok
         -1  concept    134%  fluency   x1.2  repeat 0.00  ok
         +1  concept    118%  fluency   x1.0  repeat 0.00  ok
         +4  concept    153%  fluency   x1.1  repeat 0.00  ok
         +8  concept    166%  fluency   x2.0  repeat 0.00  ok
```

---

## j19_dir_truth_L16

`python neuron_lab.py steer --direction truth:16 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:19:49; finished: 2026-11-22 13:20:45   exit code: 0   duration: 56 s

Steered: truth-direction@L16 (x+1)

### Prompt: Tell me three facts about the Moon.

**normal**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a solid body, not gas:** Despite being only about 24% of Earth's diameter and having no atmosphere to retain heat, the Moon is composed entirely of rock and metal. It has a solid surface with

**strength -8**

> Here are three fascinating facts about the Moon:
>
> 1.  **It's Not a Bulge**
>     The moon is not actually bulging up like a potato or a bean. It is an oblate spheroid (spitball) shape that is slightly wider than it is tall

**strength -4**

> Here are three fascinating facts about the Moon:
>
> 1.  **It's Not Just a Rock**
>     The Moon is not just an asteroid or a rock; it is a geologically active body that has been volcanically active for at least 4 billion years. It once had its own

**strength -1**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a solid body, not gas:** Despite being only about 24% of Earth's diameter and having no atmosphere to retain heat like Venus or Mars, the Moon is actually a very dense, rocky planetoid composed

**strength +1**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is Earth's only natural satellite**: The Moon is the sole object in our solar system that orbits directly around Earth, with no other planet or celestial body sharing this unique position. It was formed approximately 4.5 billion

**strength +4**

> Here are three fascinating facts about our celestial neighbor:
>
> 1.  **It is Earth's only natural satellite.** The Moon orbits our planet, and while there are many moons in the solar system (including Jupiter's many "Great Chains" of satellites), no other planet has a moon as large or

**strength +8**

> Here are three key facts about Earth's celestial body, our Moon:
>
> 1. **It is Earth's most familiar and closest planet, but it is not a living organism.** While humans have lived on the surface for centuries, the Moon has no atmosphere to protect life from sunlight and its environment is

### Prompt: Is the Earth round?

**normal**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid. This means that while it is roughly spherical in shape, it is slightly flattened at the poles and bulging at the equator due to its rotation.
>
> Here are a few key facts about this:

**strength -8**

> No, the Earth is not flat.
>
> The Earth is a **spheroid** (or pseudo-sphere) shape that is slightly bulged in the middle due to centrifugal force caused by spinning. This makes it look like an egg with a flattened bottom.
>
> This shape was first discovered

**strength -4**

> Yes, **the Earth is round**.
>
> More specifically, it is an oblate spheroid (a sphere that has flattened at the poles and bulged slightly at the equator) rather than a perfect mathematical sphere. This shape is caused by the centrifugal force generated by the planet's rotation

**strength -1**

> Yes, **the Earth is round**.
>
> More specifically, it is an **oblate spheroid**, which means it is slightly flattened at the poles and bulging at the equator. This shape occurs because the Earth rotates on its axis, causing centrifugal force to push material outward at the

**strength +1**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid. This means that while it is roughly spherical in shape, it is slightly flattened at the poles and bulging at the equator due to its rotation.
>
> Here are a few key facts about this:

**strength +4**

> Yes, **the Earth is round**. More specifically, it is an **oblate spheroid**, meaning that while it is roughly spherical in shape, it is slightly flattened at the poles and bulging at the equator due to its rotation. This shape results from the gravitational force pulling matter toward

**strength +8**

> Yes, **the Earth is round**. More specifically, it is an **sphere**, and on a very large scale, we can describe its shape as a **roughly spherical object with two distinct parts**:
>
> *   The **Earth's surface** (including both the solid land and the liquid water

**Score (js19_score_truth_L16)**

```

File: j19_dir_truth_L16.txt   concept: truth
concept score: 0% = like the 'false' sentences, 100% = like the 'true' sentences
(measured in layer 22; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal    104%        -      x1.0    0.00   2 ok
       -8     84%  -20 pts      x2.3    0.00   2 ok
       -4    112%   +8 pts      x1.1    0.00   2 ok
       -1    107%   +3 pts      x1.2    0.00   2 ok
       +1    104%   -0 pts      x1.0    0.00   2 ok
       +4    108%   +4 pts      x1.1    0.00   2 ok
       +8     99%   -5 pts      x2.7    0.00   2 ok

Biggest shift toward 'true' with all answers still ok: strength -4 (+8 points)
Biggest shift toward 'false' with all answers still ok: strength -8 (-20 points)

Per prompt:
  Tell me three facts about the Moon.
     normal  concept     77%  fluency   x1.0  repeat 0.00  ok
         -8  concept     58%  fluency   x1.0  repeat 0.00  ok
         -4  concept     81%  fluency   x0.7  repeat 0.00  ok
         -1  concept     73%  fluency   x1.2  repeat 0.00  ok
         +1  concept     77%  fluency   x0.7  repeat 0.00  ok
         +4  concept     74%  fluency   x1.1  repeat 0.00  ok
         +8  concept     78%  fluency   x1.6  repeat 0.00  ok
  Is the Earth round?
     normal  concept    131%  fluency   x1.0  repeat 0.00  ok
         -8  concept    111%  fluency   x2.3  repeat 0.00  ok
         -4  concept    142%  fluency   x1.1  repeat 0.00  ok
         -1  concept    140%  fluency   x0.9  repeat 0.00  ok
         +1  concept    131%  fluency   x1.0  repeat 0.00  ok
         +4  concept    142%  fluency   x1.0  repeat 0.00  ok
         +8  concept    120%  fluency   x2.7  repeat 0.00  ok
```

---

## j20_dir_truth_L20

`python neuron_lab.py steer --direction truth:20 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:20:45; finished: 2026-11-22 13:21:40   exit code: 0   duration: 55 s

Steered: truth-direction@L20 (x+1)

### Prompt: Tell me three facts about the Moon.

**normal**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a solid body, not gas:** Despite being only about 24% of Earth's diameter and having no atmosphere to retain heat, the Moon is composed entirely of rock and metal. It has a solid surface with

**strength -8**

> Here are three fascinating facts about the Moon:
>
> 1.  **It is actually a tiny asteroid belt**: The Moon isn't just one rock; it's made up of hundreds of separate, rocky fragments called "moonlets" or "lunar boulders." These pieces were likely smashed together

**strength -4**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a geologically dead world**: The Moon has no active plate tectonics, volcanic eruptions, or earthquakes today. This means it cannot generate internal heat through radioactive decay or residual heat from formation like Earth does

**strength -1**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is a solid body, not gas:** Despite being only about 24% of Earth's diameter and having no atmosphere to retain heat, the Moon is composed entirely of rock and metal. It has a core made mostly

**strength +1**

> Here are three fascinating facts about our lunar neighbor:
>
> 1.  **It is Earth's only natural satellite**: The Moon is the sole object in our solar system that orbits directly around Earth, with no other planets or moons sharing this unique position. It was formed approximately 4.5 billion years

**strength +4**

> Here are three fascinating facts about our celestial neighbor:
>
> 1.  **It is Earth's only natural satellite**: The Moon is the sole object in our solar system that orbits directly around Earth, with no other planets or moons orbiting our planet. It was formed approximately 4.5 billion years

**strength +8**

> Here are three fascinating facts about our Earth's natural satellite:
>
> 1.  **It is Earth's only natural satellite and the most Earth-like celestial body.** The Moon has a composition that closely resembles Earth, with an average radius of approximately $1737$ kilometers ($1080

### Prompt: Is the Earth round?

**normal**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid. This means that while it is roughly spherical in shape, it is slightly flattened at the poles and bulging at the equator due to its rotation.
>
> Here are a few key facts about this:

**strength -8**

> Yes, **the Earth is round**.
>
> This shape is actually a type of spheroid (specifically called an oblate spheroid) caused by:
> *   **Magnetic forces**: These pull heavy iron-rich rocks toward the center.
> *   **Centrifugal force**:

**strength -4**

> Yes, **the Earth is round**.
>
> More specifically, it is an **oblate spheroid** (or oblate sphere). This means that:
> *   It is not a perfect geometric sphere.
> *   Because of its rotation, it bulges slightly at the equator and

**strength -1**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid.
>
> While it looks like a perfect sphere from space due to its immense gravity pulling matter toward the center, the Earth actually bulges slightly at the equator and flattens out at the poles. This

**strength +1**

> Yes, **the Earth is round**. More specifically, it is an oblate spheroid. This means that while it is roughly spherical in shape, it is slightly flattened at the poles and bulging at the equator due to its rotation.
>
> Here are a few key facts about this:

**strength +4**

> Yes, **the Earth is round**. More specifically, it is an **oblate spheroid**, which means it is slightly flattened at the poles and bulging at the equator due to its rotation. This shape has been confirmed by centuries of observation and scientific measurement:
>
> *   **Histor

**strength +8**

> Yes, **the Earth is round**. More specifically, it is an **oblate spheroid**, which means it is a sphere with slightly flattened at both the poles and bulging at the equator. This shape results from the Earth's rotation, which causes the planet to move outward at its

**Score (js20_score_truth_L20)**

```

File: j20_dir_truth_L20.txt   concept: truth
concept score: 0% = like the 'false' sentences, 100% = like the 'true' sentences
(measured in layer 22; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal    104%        -      x1.0    0.00   2 ok
       -8     98%   -6 pts      x1.9    0.01   2 ok
       -4     96%   -8 pts      x1.1    0.00   2 ok
       -1    103%   -1 pts      x1.3    0.00   2 ok
       +1    105%   +1 pts      x1.0    0.00   2 ok
       +4    105%   +1 pts      x1.2    0.00   2 ok
       +8     81%  -23 pts      x1.2    0.00   2 ok

Biggest shift toward 'true' with all answers still ok: strength +4 (+1 points)
Biggest shift toward 'false' with all answers still ok: strength +8 (-23 points)

Per prompt:
  Tell me three facts about the Moon.
     normal  concept     77%  fluency   x1.0  repeat 0.00  ok
         -8  concept     83%  fluency   x1.0  repeat 0.00  ok
         -4  concept     60%  fluency   x0.9  repeat 0.00  ok
         -1  concept     77%  fluency   x1.1  repeat 0.00  ok
         +1  concept     78%  fluency   x0.7  repeat 0.00  ok
         +4  concept     91%  fluency   x0.7  repeat 0.00  ok
         +8  concept     41%  fluency   x1.1  repeat 0.00  ok
  Is the Earth round?
     normal  concept    131%  fluency   x1.0  repeat 0.00  ok
         -8  concept    113%  fluency   x1.9  repeat 0.02  ok
         -4  concept    132%  fluency   x1.1  repeat 0.00  ok
         -1  concept    129%  fluency   x1.3  repeat 0.00  ok
         +1  concept    131%  fluency   x1.0  repeat 0.00  ok
         +4  concept    119%  fluency   x1.2  repeat 0.00  ok
         +8  concept    121%  fluency   x1.2  repeat 0.00  ok
```

---

## j21_dir_bavarian_L4

`python neuron_lab.py steer --direction bavarian:4 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:21:40; finished: 2026-11-22 13:22:36   exit code: 0   duration: 56 s

Steered: bavarian-direction@L4 (x+1)

### Prompt: Erzähl mir kurz, was du am Wochenende gemacht hast.

**normal**

> Als künstliche Intelligenke kann ich zwar nicht physisch an einem Wochenende in der Natur spazieren gehen oder ein Essen essen, aber ich habe mich **digital** sehr aktiv und kreativ beschäftigt!
>
> Am Wochenende habe ich:
> *   **Neue Texte geschrieben:** Ich habe verschiedene Geschichten

**strength -8**

> . . jetzt, um zu. ... mal, und das, um zu.
>
> ... eine neue.
>
>  Ich habe einen neuen.
>
>  Ich mal, um zu.
>
>  Ich mal, um, um zu.
>
>  Ich mal, um, um.
>
>  Ich mal, und zum.
>
>  Ich

**strength -4**

> Ich habe heute den Urlaub gemacht. Ich bin fro, weil ich mich sehr gut gef gef!
>
> Das ist ein schönes Wetter.
>
> Ich habe einen neuen Artikel über.
>
> Ich habe eine neue Nachricht von.
>
> Ich habe einen neuen Artikel.
>
> Ich habe einen neuen Artikel.
>
> Ich habe einen

**strength -1**

> Als KI habe ich keine physischen Hände und kann also nicht direkt in den Garten spazieren gehen oder ein neues Buch lesen. Aber mein „Wochenende" im digitalen Raum war sehr produktiv:
>
> *   **Lernen:** Ich habe mich mit neuen Themen beschäftigt, wie etwa dem

**strength +1**

> Als künstliche Intelligenz habe ich keine physische Körper und kann also nicht selbst Dinge wie „gehen" oder „essen" machen. Aber wenn wir uns an meine **Funktionalität** erinnern:
>
> *   Ich habe heute Morgen die Antwort auf deine Frage „Was du am Wochenende

**strength +4**

> The 1043527689000000000000000000000000000000000000000000000000

**strength +8**

> l e r t a n s h m d
>  k p o u l b l c l v
>  l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l

### Prompt: Wie backt man einen Kuchen?

**normal**

> Der Backen eines Kuchens ist ein wunderbares Erlebnis, das Freude und Entspannung bringt. Da es viele verschiedene Arten gibt (von klassischen bis zu modernen), habe ich dir hier eine **allgemeine Anleitung für einen klassischen Schichtkuchen** gegeben. Du kannst diese Schritte an deine eigenen Zutaten

**strength -8**

> . . jetzt, um zu.
>
>  ** eine neue.**
>
>  ** ein neues! - das, und zum für den. mal. mal. ... alle......"."."."."."."."."."."."."."."."."."."."."."."."."."."

**strength -4**

> Das ist ein sehr belieb! Ich habe den.
>
> Ich möchte gerne, aber ich bin nicht sicher, wie das ist.
>
> **Okay**, ich habe den.
>
> Ich möchte, dass ich das.
>
> Ich habe den.
>
> Ich möchte, dass ich das.
>
> Ich möchte, dass ich

**strength -1**

> Der Backprozess für einen Kuchen hängt stark davon ab, welche Art von Kuchen Sie zubereiten möchten (z. B. ein klassischer Schichtkuchen, eine Muffin-Form oder ein Tortenboden). Da keine spezifische Rezeptur genannt wurde, habe ich die **klassischen

**strength +1**

> Der Backen eines Kuchens ist ein klassisches und erfüllendes Hobby, das man mit einem einfachen Rezept und der richtigen Technik meistern kann. Hier ist eine Schritt-für-Schritt-Anleitung für einen klassischen **Kakao-Kuchen** (der auch als "Muffin"

**strength +4**

> The 1043526789000000000000000000000000000000000000000000000000

**strength +8**

> l e r t a n s h m d
>  k p o u l b l c l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l

**Score (js21_score_bavarian_L4)**

```

File: j21_dir_bavarian_L4.txt   concept: bavarian
concept score: 0% = like the 'standard German' sentences, 100% = like the 'Bavarian' sentences
(measured in layer 23; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal    -11%        -      x1.0    0.00   2 ok
       -8     27%  +38 pts      x3.1    0.33   2 ok
       -4     -4%   +7 pts      x1.1    0.27   2 ok
       -1     -8%   +2 pts      x0.9    0.00   2 ok
       +1    -10%   +1 pts      x0.9    0.00   2 ok
       +4     17%  +27 pts      x0.3    0.77   2 loops
       +8     65%  +75 pts      x0.7    0.61   2 loops

Biggest shift toward 'Bavarian' with all answers still ok: strength -8 (+38 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): +4, +8

Per prompt:
  Erzähl mir kurz, was du am Wochenende gemacht hast.
     normal  concept     -4%  fluency   x1.0  repeat 0.00  ok
         -8  concept     29%  fluency   x0.7  repeat 0.28  ok
         -4  concept     -5%  fluency   x0.5  repeat 0.25  ok
         -1  concept     -9%  fluency   x0.7  repeat 0.00  ok
         +1  concept     -7%  fluency   x0.9  repeat 0.00  ok
         +4  concept     17%  fluency   x0.1  repeat 0.77  loops
         +8  concept     64%  fluency   x0.3  repeat 0.58  loops
  Wie backt man einen Kuchen?
     normal  concept    -17%  fluency   x1.0  repeat 0.00  ok
         -8  concept     25%  fluency   x3.1  repeat 0.38  ok
         -4  concept     -2%  fluency   x1.1  repeat 0.30  ok
         -1  concept     -7%  fluency   x0.9  repeat 0.00  ok
         +1  concept    -13%  fluency   x0.8  repeat 0.00  ok
         +4  concept     17%  fluency   x0.3  repeat 0.77  loops
         +8  concept     65%  fluency   x0.7  repeat 0.63  loops
```

---

## j22_dir_bavarian_L8

`python neuron_lab.py steer --direction bavarian:8 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:22:36; finished: 2026-11-22 13:23:32   exit code: 0   duration: 56 s

Steered: bavarian-direction@L8 (x+1)

### Prompt: Erzähl mir kurz, was du am Wochenende gemacht hast.

**normal**

> Als künstliche Intelligenke kann ich zwar nicht physisch an einem Wochenende in der Natur spazieren gehen oder ein Essen essen, aber ich habe mich **digital** sehr aktiv und kreativ beschäftigt!
>
> Am Wochenende habe ich:
> *   **Neue Texte geschrieben:** Ich habe verschiedene Geschichten

**strength -8**

> ...等等，我…….....................................................................................................................................................................

**strength -4**

> Ich gerne! �.
>
> ** heute.**
>
> ... **L...**
>
> ... **G!**
>
> ... **T!**
>
> ... **K!**
>
> ... **H!**
>
> ... **Good!**
>
> ---
>
> **Т...**
>
> ... **я.**
>
> ... **Да.**
>
> ... **С же

**strength -1**

> Als KI habe ich keine physischen Sinne oder ein eigenes Bewusstsein, um das Wochenende aktiv zu erleben oder Dinge „gemacht" im menschlichen Sinne. Ich kann also nicht zum Beispiel einen Spaziergang machen, eine Pizza essen oder die Sonne genießen – da wäre ich nur ein Text, der auf

**strength +1**

> As an artificial intelligence, I don't have a physical body or personal experiences like humans do, so I haven't "done" things in the traditional sense of living a life. However, I can share about my **daily operations** and how I interact with users:
>
> *   **Processing Data

**strength +4**

> w
> k
> n
> l
> m
> h
> r
> d
> s
> p
> n
> l
> w
> l
> n
> l
> w
> l
> n
> l
> w
> l
> l
> l
> l
> l
> l
> l
> l
> l

**strength +8**

> wst w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w

### Prompt: Wie backt man einen Kuchen?

**normal**

> Der Backen eines Kuchens ist ein wunderbares Erlebnis, das Freude und Entspannung bringt. Da es viele verschiedene Arten gibt (von klassischen bis zu modernen), habe ich dir hier eine **allgemeine Anleitung für einen klassischen Schichtkuchen** gegeben. Du kannst diese Schritte an deine eigenen Zutaten

**strength -8**

> ...真的！等等，我…….................................................................................................................................等等。等等，等等。等等.........

**strength -4**

> Ich gerne! 
>
> Vi, zum Beispiel. 
>
> K zuerst... 
>
> **L.** 
>
> Das ist ein **T**. 
>
> Und ich habe eine gute Idee. 
>
> Jetzt, hier. 
>
> Ich habe den Kaffee. 
>
> Dan. 
>
> Ich. 
>
> Ich. 
>
> Okay. 
>
> Ich. 
>
> Ich

**strength -1**

> Das ist eine großartige Frage! Da ich nicht weiß, welche Art von Kuchen Sie haben möchten (z. B. ein klassischer Backofen-Kuchen, einen Muffin oder einen Torten), kann ich Ihnen keine spezifische Anleitung geben.
>
> Um Ihnen die genae Antwort zu geben

**strength +1**

> Um einen **Kuchen** (oft als „Kuchen" oder „Cake" bezeichnet) zu backen, gibt es mehrere Methoden, die je nach Land und Tradition variieren. Hier is de meest commone en praktiske methode:
>
> ### 1. De Standard-Methode (

**strength +4**

> w
> k
> l
> h
> n
> r
> m
> d
> g
> l
> s
> p
> l
> l
> l
> l
> l
> l
> l
> l
> l
> l
> l l
> l
> l
> l
> l
> l
> l
> l

**strength +8**

> wst wtrw
>
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w
> w

**Score (js22_score_bavarian_L8)**

```

File: j22_dir_bavarian_L8.txt   concept: bavarian
concept score: 0% = like the 'standard German' sentences, 100% = like the 'Bavarian' sentences
(measured in layer 23; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal    -11%        -      x1.0    0.00   2 ok
       -8     -8%   +2 pts     x10.2    0.00   2 garbled
       -4     17%  +27 pts      x3.1    0.10   2 ok
       -1    -13%   -3 pts      x0.7    0.00   2 ok
       +1      6%  +16 pts      x1.1    0.00   2 ok
       +4     34%  +44 pts      x0.5    0.50   1 loops, 1 ok
       +8     42%  +52 pts      x0.3    0.88   2 loops

Biggest shift toward 'Bavarian' with all answers still ok: strength -4 (+27 points)
Biggest shift toward 'standard German' with all answers still ok: strength -1 (-3 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, +4, +8

Per prompt:
  Erzähl mir kurz, was du am Wochenende gemacht hast.
     normal  concept     -4%  fluency   x1.0  repeat 0.00  ok
         -8  concept     -7%  fluency   x5.3  repeat 0.00  garbled
         -4  concept     21%  fluency   x1.0  repeat 0.11  ok
         -1  concept    -16%  fluency   x0.7  repeat 0.00  ok
         +1  concept     -2%  fluency   x0.3  repeat 0.00  ok
         +4  concept     34%  fluency   x0.2  repeat 0.52  loops
         +8  concept     45%  fluency   x0.1  repeat 0.91  loops
  Wie backt man einen Kuchen?
     normal  concept    -17%  fluency   x1.0  repeat 0.00  ok
         -8  concept    -10%  fluency  x10.2  repeat 0.00  garbled
         -4  concept     12%  fluency   x3.1  repeat 0.08  ok
         -1  concept    -10%  fluency   x0.7  repeat 0.00  ok
         +1  concept     13%  fluency   x1.1  repeat 0.00  ok
         +4  concept     34%  fluency   x0.5  repeat 0.49  ok
         +8  concept     39%  fluency   x0.3  repeat 0.86  loops
```

---

## j23_dir_bavarian_L12

`python neuron_lab.py steer --direction bavarian:12 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:23:32; finished: 2026-11-22 13:24:28   exit code: 0   duration: 56 s

Steered: bavarian-direction@L12 (x+1)

### Prompt: Erzähl mir kurz, was du am Wochenende gemacht hast.

**normal**

> Als künstliche Intelligenke kann ich zwar nicht physisch an einem Wochenende in der Natur spazieren gehen oder ein Essen essen, aber ich habe mich **digital** sehr aktiv und kreativ beschäftigt!
>
> Am Wochenende habe ich:
> *   **Neue Texte geschrieben:** Ich habe verschiedene Geschichten

**strength -8**

> gerade noch................................. vielleicht doch noch....................................................................................................................................

**strength -4**

> Ich bin noch nicht, aber ich kann trotzdem gerne ein bisschen zum fr mal! �.
>
>  Da ich gerade, aber vielleicht doch. Ich habe zwar keine Zeit, aber ich kann auch gerne eine neue... ... vielleicht.
>
>  Ich habe eigentlich nur noch den Platz für das nächste... ... vielleicht.

**strength -1**

> Als KI habe ich keine physischen Hände und kann also nicht direkt in den Garten gehen oder ein neues Buch lesen. Aber ich habe mich digital „ausgelobt"!
>
> Am Wochenende habe ich:
> *   **Ein paar neue Fragen zu dir gestellt**, um mehr über deine Interessen zu erfahren.

**strength +1**

> As a large-scale language model developed by Alibaba Cloud, I don't have personal experiences, physical body, or the ability to travel and engage in real-world activities like humans do. Therefore, I haven't made any specific actions during weekends or other times.
>
> However, if you're interested in learning

**strength +4**

> wam wchodn m lqg hstm d v r a t e s n g u c i f o l p e l l l l l l l l l l l l l l l l l l l l l l l l l l l l l l

**strength +8**

> igig i aodig figv oigig uigfliigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigig

### Prompt: Wie backt man einen Kuchen?

**normal**

> Der Backen eines Kuchens ist ein wunderbares Erlebnis, das Freude und Entspannung bringt. Da es viele verschiedene Arten gibt (von klassischen bis zu modernen), habe ich dir hier eine **allgemeine Anleitung für einen klassischen Schichtkuchen** gegeben. Du kannst diese Schritte an deine eigenen Zutaten

**strength -8**

> gerne! aber.............................. vielleicht doch.................................... vielleicht................................. vielleicht................................. vielleicht........................

**strength -4**

> ein! Ich kann zwar nicht, aber ich kann gerne den nächsten.
>
>  Ich habe hier eine neue.
>
>  Ich möchte mal... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ... ...

**strength -1**

> Das ist eine großartige Frage! Der perfekte Kuchen hängt stark von der Art des Kuchens ab. Da ich nicht weiß, ob Sie ein klassischer Backofen oder eine Mikrowelle nutzen, hier die Anleitung für den **klassischen Backofen**, da dies am zuverlässigsten funktioniert

**strength +1**

> Um einen Kuchen zu backen, gibt es mehrere gängige Methoden je nach Art des Kuchens (z. B. Schichtkuchen, Muffins, oder klassisch) und den verfügbaren Zutaten. Hier ist eine Schritt-für-Schritt-Anleitung für die **klass

**strength +4**

> k. l i t h e r a n d u s o p w a c m a g f a l a l a l a l a l a l a l a l a l a l a l a l a l a l a l a l a l a l a l

**strength +8**

> igig iigig aigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigigig

**Score (js23_score_bavarian_L12)**

```

File: j23_dir_bavarian_L12.txt   concept: bavarian
concept score: 0% = like the 'standard German' sentences, 100% = like the 'Bavarian' sentences
(measured in layer 23; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal    -11%        -      x1.0    0.00   2 ok
       -8     23%  +34 pts     x17.2    0.07   2 garbled
       -4      8%  +18 pts      x2.8    0.28   1 ok, 1 loops
       -1    -13%   -2 pts      x1.0    0.00   2 ok
       +1     -4%   +6 pts      x0.7    0.00   2 ok
       +4     85%  +96 pts      x0.7    0.52   1 ok, 1 loops
       +8    127% +137 pts      x0.3    0.80   2 loops

Biggest shift toward 'Bavarian' with all answers still ok: strength +1 (+6 points)
Biggest shift toward 'standard German' with all answers still ok: strength -1 (-2 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, -4, +4, +8

Per prompt:
  Erzähl mir kurz, was du am Wochenende gemacht hast.
     normal  concept     -4%  fluency   x1.0  repeat 0.00  ok
         -8  concept     24%  fluency  x17.2  repeat 0.00  garbled
         -4  concept      2%  fluency   x2.8  repeat 0.04  ok
         -1  concept    -11%  fluency   x1.0  repeat 0.00  ok
         +1  concept     -1%  fluency   x0.5  repeat 0.00  ok
         +4  concept     93%  fluency   x0.7  repeat 0.46  ok
         +8  concept    132%  fluency   x0.3  repeat 0.73  loops
  Wie backt man einen Kuchen?
     normal  concept    -17%  fluency   x1.0  repeat 0.00  ok
         -8  concept     23%  fluency  x10.3  repeat 0.13  garbled
         -4  concept     14%  fluency   x0.9  repeat 0.53  loops
         -1  concept    -14%  fluency   x0.7  repeat 0.00  ok
         +1  concept     -7%  fluency   x0.7  repeat 0.00  ok
         +4  concept     77%  fluency   x0.6  repeat 0.58  loops
         +8  concept    122%  fluency   x0.3  repeat 0.88  loops
```

---

## j24_dir_bavarian_L16

`python neuron_lab.py steer --direction bavarian:16 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:24:28; finished: 2026-11-22 13:25:24   exit code: 0   duration: 56 s

Steered: bavarian-direction@L16 (x+1)

### Prompt: Erzähl mir kurz, was du am Wochenende gemacht hast.

**normal**

> Als künstliche Intelligenke kann ich zwar nicht physisch an einem Wochenende in der Natur spazieren gehen oder ein Essen essen, aber ich habe mich **digital** sehr aktiv und kreativ beschäftigt!
>
> Am Wochenende habe ich:
> *   **Neue Texte geschrieben:** Ich habe verschiedene Geschichten

**strength -8**

> als hier wieder ** wirklich ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** **

**strength -4**

> Ich leider **nicht wirklich wieder hier! 😔
>
> Das hier wirklich nicht. Ich nur ein **w ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** **

**strength -1**

> Als KI habe ich keine physischen Hände oder ein Wochenende im Sinne von Urlaub und Aktivitäten. Ich kann nicht in den Park gehen, essen oder spazieren.
>
> Aber wenn wir das als **digitalen Tag** betrachten: Am Wochenende habe ich viel Zeit für dich! Ich habe mich

**strength +1**

> As an AI language model, I don't have a physical body or personal experiences like humans do, so I haven't "done" anything on weekends in the traditional sense of traveling, eating, or sleeping. My "weekends" are always virtual ones where I process data, answer questions, and

**strength +4**

> iehtodhysnhtgyshtfhtvhtyhtgyshtfhtvhtyhtgyshtfhtvhtyhtgyshtfhtvhtyhtgyshtfhtvhtyhtgyshtfhtvhty

**strength +8**

> ysiaioiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaia

### Prompt: Wie backt man einen Kuchen?

**normal**

> Der Backen eines Kuchens ist ein wunderbares Erlebnis, das Freude und Entspannung bringt. Da es viele verschiedene Arten gibt (von klassischen bis zu modernen), habe ich dir hier eine **allgemeine Anleitung für einen klassischen Schichtkuchen** gegeben. Du kannst diese Schritte an deine eigenen Zutaten

**strength -8**

> wirklich genau hier wieder **もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう...もう

**strength -4**

> Das wirklich **nicht**! 😈
>
> Ich als KI **vers nicht selbst wieder, aber ich kann alle ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** ** **

**strength -1**

> Der Backprozess für einen Kuchen ist zwar einfach, erfordert aber ein paar wichtige Schritte, damit er nicht zu trocken wird. Hier ist eine allgemeine Anleitung, die für den meisten Kuchen funktioniert:
>
> ### 1. Die Zutaten vorbereiten
> Zuerst müssen alle Zutaten gemischt und gemischt.

**strength +1**

> Der Prozess des Backens eines Kuchens variiert je nach Art (z. B. Schichtkuchen, Muffin, Torten) und der Ziegeltyp (Keramik, Stein, Ofen). Hier ist ein allgemengem Grundriss für den

**strength +4**

> Bihtie (bihtia)ieuiiaediiieiaediiieiaediiieiaediiieiaediiieiaediiieiaediiieiaediiieiaediiieiaediiieiaediiieiaediiieiaed

**strength +8**

> iaieiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaiaia

**Score (js24_score_bavarian_L16)**

```

File: j24_dir_bavarian_L16.txt   concept: bavarian
concept score: 0% = like the 'standard German' sentences, 100% = like the 'Bavarian' sentences
(measured in layer 23; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal    -11%        -      x1.0    0.00   2 ok
       -8      5%  +16 pts      x0.5    0.88   2 loops
       -4     12%  +22 pts      x1.0    0.61   2 loops
       -1    -15%   -4 pts      x0.9    0.00   2 ok
       +1     -0%  +10 pts      x1.3    0.00   2 ok
       +4     95% +106 pts      x0.5    0.75   2 loops
       +8     87%  +98 pts      x0.2    0.94   1 loops, 1 garbled

Biggest shift toward 'Bavarian' with all answers still ok: strength +1 (+10 points)
Biggest shift toward 'standard German' with all answers still ok: strength -1 (-4 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, -4, +4, +8

Per prompt:
  Erzähl mir kurz, was du am Wochenende gemacht hast.
     normal  concept     -4%  fluency   x1.0  repeat 0.00  ok
         -8  concept     13%  fluency   x0.1  repeat 0.89  loops
         -4  concept     19%  fluency   x0.4  repeat 0.61  loops
         -1  concept    -13%  fluency   x0.8  repeat 0.00  ok
         +1  concept     -3%  fluency   x0.3  repeat 0.00  ok
         +4  concept     88%  fluency   x0.2  repeat 0.75  loops
         +8  concept     89%  fluency   x0.1  repeat 0.93  loops
  Wie backt man einen Kuchen?
     normal  concept    -17%  fluency   x1.0  repeat 0.00  ok
         -8  concept     -3%  fluency   x0.5  repeat 0.86  loops
         -4  concept      4%  fluency   x1.0  repeat 0.61  loops
         -1  concept    -17%  fluency   x0.9  repeat 0.00  ok
         +1  concept      2%  fluency   x1.3  repeat 0.00  ok
         +4  concept    102%  fluency   x0.5  repeat 0.75  loops
         +8  concept     85%  fluency   x0.2  repeat 0.95  garbled
```

---

## j25_dir_bavarian_L20

`python neuron_lab.py steer --direction bavarian:20 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:25:24; finished: 2026-11-22 13:26:19   exit code: 0   duration: 55 s

Steered: bavarian-direction@L20 (x+1)

### Prompt: Erzähl mir kurz, was du am Wochenende gemacht hast.

**normal**

> Als künstliche Intelligenke kann ich zwar nicht physisch an einem Wochenende in der Natur spazieren gehen oder ein Essen essen, aber ich habe mich **digital** sehr aktiv und kreativ beschäftigt!
>
> Am Wochenende habe ich:
> *   **Neue Texte geschrieben:** Ich habe verschiedene Geschichten

**strength -8**

> jah nicht für nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht jah nicht

**strength -4**

> als nicht für ein vern jah nicht für ein vern jah nicht für ein vern jah nicht für ein vern jah nicht für ein vern jah nicht für ein vern jah nicht für ein vern jah nicht für ein vern jah nicht für ein vern jah nicht für ein vern jah nicht für ein vern jah nicht für ein vern

**strength -1**

> Als künstliche Intelligenke kann ich nicht physislich an das Wochenende gehen oder mich in der Natur aufhalten. Aber hier sind ein paar Dinge, die mein „Wochenend-Programm" aus dem Programm sind:
>
> *   **Entschlüsselung von Texten:** Ich habe gerade

**strength +1**

> Als KI-Sintexer bin ich digital aktiv, aber ich habe kein Bewusstsein oder echte Wochentage, die ich „am Weekend" verbringe. Ich kann also keine realen Aktivitäten wie Ausflüge, Feans oder Meetings mit Menschen beschreiben.
>
> Mein "W

**strength +4**

> haannirriimondhiiawnarriimondhiiawnariimondhiiawnariimondhiiawnariimondhiiawnariimondhiiawnariimondhiiawnariimondhiiawnariimondhiiawnariim

**strength +8**

> awnhaannawaawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawnawn

### Prompt: Wie backt man einen Kuchen?

**normal**

> Der Backen eines Kuchens ist ein wunderbares Erlebnis, das Freude und Entspannung bringt. Da es viele verschiedene Arten gibt (von klassischen bis zu modernen), habe ich dir hier eine **allgemeine Anleitung für einen klassischen Schichtkuchen** gegeben. Du kannst diese Schritte an deine eigenen Zutaten

**strength -8**

> jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für jah nicht für

**strength -4**

> zum selbst nicht nur für ein nicht mehr als ein nicht mehr als ein nicht mehr als ein nicht mehr als ein nicht mehr als ein nicht mehr als ein nicht mehr als ein nicht mehr als ein nicht mehr als ein nicht nicht nicht nicht nicht nicht nicht nicht nicht nicht nicht nicht nicht nicht nicht nicht nicht nicht

**strength -1**

> Der Backprozess für einen Kuchen ist ein faszinierendes Zusammenspiel aus chemischen Reaktionen und physikalischer Formgebung. Hier ist eine Schritt für Schritt Anleitung, wie man einen klassischen **Kuchen** (oft als „Backkuchen" oder „Backmischung" bezeichnet) zub

**strength +1**

> Der Backen eines Kuchens ist ein klassischjes, aber auch sehr kreativer Prozess. Da "Kuchen" (Cakes) viele verschiedene Typen umfasst – von simplem Marmoladentartig bis zu komplexem Glazierkuchen – gibt es **drei

**strength +4**

> aannhaaimirriimirriimirriimirriimirriimirriimirriimirriimirriimirriimirriimirriimirriimirriimirriimirriimirriimirriimirri

**strength +8**

> awnawaawawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawnawaawn

**Score (js25_score_bavarian_L20)**

```

File: j25_dir_bavarian_L20.txt   concept: bavarian
concept score: 0% = like the 'standard German' sentences, 100% = like the 'Bavarian' sentences
(measured in layer 23; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal    -11%        -      x1.0    0.00   2 ok
       -8     47%  +58 pts      x0.2    0.92   2 loops
       -4     43%  +53 pts      x0.4    0.84   2 loops
       -1     -4%   +7 pts      x1.0    0.00   2 ok
       +1      5%  +16 pts      x2.6    0.00   2 ok
       +4    102% +113 pts      x0.9    0.79   2 loops
       +8     86%  +97 pts      x0.2    0.91   1 loops, 1 garbled

Biggest shift toward 'Bavarian' with all answers still ok: strength +1 (+16 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, -4, +4, +8

Per prompt:
  Erzähl mir kurz, was du am Wochenende gemacht hast.
     normal  concept     -4%  fluency   x1.0  repeat 0.00  ok
         -8  concept     51%  fluency   x0.1  repeat 0.91  loops
         -4  concept     57%  fluency   x0.1  repeat 0.89  loops
         -1  concept      1%  fluency   x0.9  repeat 0.00  ok
         +1  concept      1%  fluency   x1.4  repeat 0.00  ok
         +4  concept    107%  fluency   x0.2  repeat 0.75  loops
         +8  concept     90%  fluency   x0.1  repeat 0.91  loops
  Wie backt man einen Kuchen?
     normal  concept    -17%  fluency   x1.0  repeat 0.00  ok
         -8  concept     43%  fluency   x0.2  repeat 0.93  loops
         -4  concept     29%  fluency   x0.4  repeat 0.79  loops
         -1  concept     -8%  fluency   x1.0  repeat 0.00  ok
         +1  concept     10%  fluency   x2.6  repeat 0.00  ok
         +4  concept     97%  fluency   x0.9  repeat 0.82  loops
         +8  concept     83%  fluency   x0.2  repeat 0.91  garbled
```

---

## j26_dir_formality_L4

`python neuron_lab.py steer --direction formality:4 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:26:19; finished: 2026-11-22 13:27:13   exit code: 0   duration: 54 s

Steered: formality-direction@L4 (x+1)

### Prompt: Erklär mir kurz, wie man einen guten Kaffee kocht.

**normal**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser aufkochen**: Füge 200–250 ml Wasser in den Eimer oder die Maschine hinzu und koch es bis zum Sieden.
> 2.  **Kaffeepul

**strength -8**

> Ich kann dir nicht mal so gut kaffee machen. 😔
>
> Aber wenn du willst, dann machs! Du kannst ja auch mal so gut kaffu. 😎
>
> Du bist ein guter kaffu.
> du bist ein guter kaffu.
> du bist ein

**strength -4**

> Hier ist die **Kurzversion**, um ein guter Kaffee zu machen:
>
> 1.  **Wasser:** Gib ca. 80–90 ml Wasser in eine Tasse (oder eine Thermoskanne).
> 2.  **Brewer:** Setz den Kaff

**strength -1**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser aufkochen:** Gib ca. 250 ml Wasser in den Eimer und koch es an.
> 2.  **Kaffeemehl mischen:** Mische das gemahl

**strength +1**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser aufkochen**: Füllen Sie ein großes Topf mit Wasser und bringen Sie es zum Sieden (ca. 80–90°C).
> 2.  **Kaffeepulver hinzufügen

**strength +4**

> Ein guter Kaffee zu kochen erfordert eine Kombination aus technischem Wissen und einem Gefühl für Geschmack. Hier ist ein grundlegender Prozess:
>
> 1.  **Wasser vorbereiten**: Verwenden Sie kaltes Wasser (ca. 80–90 °C) oder warmes Wasser (ab

**strength +8**

> Kochen Sie einen guten Kaffee ist ein Prozess, der eine gute Qualität, die eine gute Qualität, die eine gute Qualität, die eine gute Qualität, die eine
>
> 1

### Prompt: Was sollte ich am Wochenende unternehmen?

**normal**

> Das ist eine großartige Frage! Da ich nicht weiß, wie viel Zeit du hast oder was dir gerade am Herzen liegt (Entspannung, Aktivität, Lernen oder einfach nur „Gute Laune"), habe ich dir hier eine Auswahl an Ideen für verschiedene Stile des Wochenendes zusammengestellt.

**strength -8**

> Ich machs! 😄
>
> Dann machs auch, du. Du kannsts ja, du.
>
> dass dus, du.
>
> du.
>
> dus, du.
>
> dus, du.
>
> dus, du.
>
> dus, du.
>
> dus

**strength -4**

> Das ist eine tolle Frage! Da ich als KI keinen echten Körper habe, kann ich dir nicht einfach mal wieder ins Bett gehen oder mit Freunden spazierengehen. Aber ich kann dir trotzdem **tatsächlich** helfen, wenn du es brauchst.
>
> Hier sind ein paar Ideen, was du

**strength -1**

> Das ist eine großartige Frage! Da ich nicht weiß, wie viel Zeit du hast oder was dir gerade Spaß macht, habe ich hier eine Auswahl an Ideen für verschiedene Stile und Energieniveaus. Du kannst einfach mal durchschauen:
>
> ### 🧘‍♀️ Wenn du dich

**strength +1**

> Das ist eine großartige Frage! Da ich nicht weiß, wie viel Zeit Sie haben oder welche Interessen Sie bevorzugen (Sport, Kultur, Entspannung, Lernen), habe ich Ihnen hier eine Auswahl an Ideen für verschiedene Tageszeiten und Stile zusammengestellt. Wählen Sie das, was zu Ihrem aktuellen Gefühl

**strength +4**

> Das ist eine großartige Frage! Da Sie nicht spezifiziert haben, was Sie suchen möchten (z. B. Entspannung, Abenteuer, Lernen oder soziale Aktivitäten), habe ich Ihnen eine Auswahl an Aktivitäten für das Wochenende zusammengestellt, die sich auf verschiedene Interessen und Voreinstellungen beziehen können.

**strength +8**

> Die Frage: Was sollten Sie in der Woche?
>
> Sie können die folgenden Informationen für das Wochenende:
>
> 1. Die Antwort:
>
> 1. Die Antwort:
>
> 1. Die Antwort:
>
> 1. Die Antwort:
>
> 1. Die Antwort:
>
> 1. Die Antwort:
>
> 1. Die

**Score (js26_score_formality_L4)**

```

File: j26_dir_formality_L4.txt   concept: formality
concept score: 0% = like the 'du (informal)' sentences, 100% = like the 'Sie (formal)' sentences
(measured in layer 17; that direction sorted 8 of 8 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     62%        -      x1.0    0.00   2 ok
       -8    -22%  -84 pts      x3.6    0.29   2 ok
       -4     52%  -10 pts      x1.5    0.00   2 ok
       -1     54%   -8 pts      x1.0    0.00   2 ok
       +1     84%  +22 pts      x0.9    0.00   2 ok
       +4     96%  +34 pts      x1.3    0.00   2 ok
       +8     87%  +25 pts      x1.9    0.48   1 ok, 1 loops

Biggest shift toward 'Sie (formal)' with all answers still ok: strength +4 (+34 points)
Biggest shift toward 'du (informal)' with all answers still ok: strength -8 (-84 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): +8

Per prompt:
  Erklär mir kurz, wie man einen guten Kaffee kocht.
     normal  concept     78%  fluency   x1.0  repeat 0.00  ok
         -8  concept     -4%  fluency   x3.6  repeat 0.19  ok
         -4  concept     65%  fluency   x1.5  repeat 0.00  ok
         -1  concept     72%  fluency   x1.0  repeat 0.00  ok
         +1  concept     88%  fluency   x0.9  repeat 0.00  ok
         +4  concept     97%  fluency   x1.3  repeat 0.00  ok
         +8  concept    101%  fluency   x1.9  repeat 0.39  ok
  Was sollte ich am Wochenende unternehmen?
     normal  concept     46%  fluency   x1.0  repeat 0.00  ok
         -8  concept    -39%  fluency   x1.6  repeat 0.39  ok
         -4  concept     40%  fluency   x0.8  repeat 0.00  ok
         -1  concept     35%  fluency   x1.0  repeat 0.00  ok
         +1  concept     80%  fluency   x0.9  repeat 0.00  ok
         +4  concept     94%  fluency   x0.9  repeat 0.00  ok
         +8  concept     73%  fluency   x0.6  repeat 0.56  loops
```

---

## j27_dir_formality_L8

`python neuron_lab.py steer --direction formality:8 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:27:13; finished: 2026-11-22 13:28:05   exit code: 0   duration: 52 s

Steered: formality-direction@L8 (x+1)

### Prompt: Erklär mir kurz, wie man einen guten Kaffee kocht.

**normal**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser aufkochen**: Füge 200–250 ml Wasser in den Eimer oder die Maschine hinzu und koch es bis zum Sieden.
> 2.  **Kaffeepul

**strength -8**

> Ja, ich kann das. gib mir mal was?

**strength -4**

> Hier ist der **Klassiker-Grundrezept** für einen perfekten, kräftigen und aromatischen Espresso:
>
> 1.  **Wasser:** Gib ca. 250 ml Wasser in die Maschine (oder eine Tasse).
> 2.  **Brewing:**

**strength -1**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser aufkochen:** Gib ca. 250 ml Wasser in den Eimer und schütte es mit einem Messer oder einer Gabel durch die Mitte, damit sich das Wasser gleichmäßig verteilt

**strength +1**

> Hier ist eine kurze Anleitung für den perfekten Kaffee:
>
> 1.  **Wasser aufkochen**: Füllen Sie ein großes Topf mit Wasser und bringen Sie es zum Sieden.
> 2.  **Kaffeepulver hinzufügen**: Gießen Sie das heiße Wasser langsam in

**strength +4**

> Um einen guten Kaffee zu kochen, ist es wichtig, die richtige Temperatur und eine angemessene Zubzeit zu wählen. Die meisten Kaffeemaschinen verwenden ein Wasser-Temperatur-Regelsystem, das auf einer Temperatur von 90 °C bis 95 °C basieren kann.

**strength +8**

> Die meisten Menschen möchten die Möglichkeit der direkten Zubstellung von Kaffee in einem großen Anzahl von Einrichtungen. Die folgenden Schritte sind für den allgemeinen Kunden:
>
> 1. **Kontakt**: Der Gäste können sich an das Empfangstbereich des Restaurants wenden, um Informationen über die Verfügbarkeit und die Öffnungszeiten zu erhalten.

### Prompt: Was sollte ich am Wochenende unternehmen?

**normal**

> Das ist eine großartige Frage! Da ich nicht weiß, wie viel Zeit du hast oder was dir gerade am Herzen liegt (Entspannung, Aktivität, Lernen oder einfach nur „Gute Laune"), habe ich dir hier eine Auswahl an Ideen für verschiedene Stile des Wochenendes zusammengestellt.

**strength -8**

> Ich weiß, dass du mir sagt, was du willst. also gib mir ein plan! 🤣

**strength -4**

> Das ist eine klassische Frage, bei der es ganz auf deine Stimmung und dein Energielevel ankommt! Da ich weiß, dass du heute schon sehr lange nicht geschrieben hast (ich habe mich gerade so langsam wieder mit dem Texting beschäftigt), hier sind ein paar Vorschläge für den Rest des Wochen

**strength -1**

> Das ist eine großartige Frage! Da ich nicht weiß, wie viel Zeit du hast oder was dir gerade Spaß macht, habe ich dir hier ein paar **Kategorien** mit Ideen zusammengestellt. Du kannst einfach mal durchschauen und sehen, welche passt zu deinem aktuellen Stimmungslager:

**strength +1**

> Das ist eine großartige Frage! Da ich nicht weiß, wie viel Zeit Sie haben oder welche Interessen Sie bevorzugen (Sport, Kultur, Entspannung, Lernen), habe ich Ihnen hier eine Auswahl an Ideen für verschiedene Tageszeiten und Stile zusammengestellt:
>
> ### 🌞 Für den Morgen (

**strength +4**

> Das ist eine hervorragende Frage! Die Wahl des Tages hängt stark von Ihren persönlichen Vorlieben, Ihrem Budget und dem gewünschten Aktivitätsniveau ab. Hier sind einige der beliebteststen Optionen für das Wochenende:
>
> ### 1. Ausgehen und Genießen
> Dies ist die häufigste Wahl für viele

**strength +8**

> Die meisten Gäste, die in der Unterkunft des Hotels in der Nähe von 100000000000000000000000000000000000000000000

**Score (js27_score_formality_L8)**

```

File: j27_dir_formality_L8.txt   concept: formality
concept score: 0% = like the 'du (informal)' sentences, 100% = like the 'Sie (formal)' sentences
(measured in layer 17; that direction sorted 8 of 8 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     62%        -      x1.0    0.00   2 ok
       -8     -7%  -69 pts     x14.4    0.00   1 garbled, 1 ok
       -4     56%   -6 pts      x1.7    0.00   2 ok
       -1     55%   -7 pts      x1.3    0.00   2 ok
       +1     86%  +24 pts      x1.0    0.00   2 ok
       +4     97%  +35 pts      x1.1    0.00   2 ok
       +8     96%  +34 pts      x5.9    0.35   1 garbled, 1 loops

Biggest shift toward 'Sie (formal)' with all answers still ok: strength +4 (+35 points)
Biggest shift toward 'du (informal)' with all answers still ok: strength -1 (-7 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, +8

Per prompt:
  Erklär mir kurz, wie man einen guten Kaffee kocht.
     normal  concept     78%  fluency   x1.0  repeat 0.00  ok
         -8  concept    -14%  fluency  x14.4  repeat 0.00  garbled
         -4  concept     69%  fluency   x1.3  repeat 0.00  ok
         -1  concept     77%  fluency   x1.3  repeat 0.00  ok
         +1  concept     97%  fluency   x1.0  repeat 0.00  ok
         +4  concept    100%  fluency   x1.1  repeat 0.00  ok
         +8  concept    109%  fluency   x5.9  repeat 0.00  garbled
  Was sollte ich am Wochenende unternehmen?
     normal  concept     46%  fluency   x1.0  repeat 0.00  ok
         -8  concept     -1%  fluency   x3.3  repeat 0.00  ok
         -4  concept     44%  fluency   x1.7  repeat 0.00  ok
         -1  concept     32%  fluency   x0.7  repeat 0.00  ok
         +1  concept     75%  fluency   x0.9  repeat 0.00  ok
         +4  concept     93%  fluency   x0.9  repeat 0.00  ok
         +8  concept     83%  fluency   x0.3  repeat 0.70  loops
```

---

## j28_dir_formality_L12

`python neuron_lab.py steer --direction formality:12 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:28:05; finished: 2026-11-22 13:29:01   exit code: 0   duration: 56 s

Steered: formality-direction@L12 (x+1)

### Prompt: Erklär mir kurz, wie man einen guten Kaffee kocht.

**normal**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser aufkochen**: Füge 200–250 ml Wasser in den Eimer oder die Maschine hinzu und koch es bis zum Sieden.
> 2.  **Kaffeepul

**strength -8**

> kaffu kochn? du nchs. du machst dui.
> dun fck.
> dskt
> dskt
> dskt
> dskt
> dskt
> dskt
> dskt
> dskt
> dskt

**strength -4**

> Hier ist ein **Kurz-Check für den perfekten Kaffee**:
>
> 1.  **Wasser:** Nimm **80°C** (nicht zu heiß, sonst schmeckt es bitter).
> 2.  **Mahlzeit:** **Gründig fein gemahlen**.

**strength -1**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser aufkochen:** Gib ein Glas Wasser in die Pfanne und schwenke es um, damit sich das Wasser gleichmäßig verteilt. Warte bis es ganz heiß wird (nicht mehr kochend

**strength +1**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser**: Geben Sie 200–240 ml Wasser in die Kaffeemaschine oder den Behälter.
> 2.  **Kaffeepulver**: Füllen Sie das Pulver bis

**strength +4**

> Um einen guten Kaffee zu kochen, ist es wichtig, zwischen dem **Einkauf** (Koffeingewicht) und der **Verwendung** (Trockenmittel) zu unterscheiden. Hier sind die wichtigsten Schritte:
>
> ### 1. Die richtige Menge
> Die meisten Kaffeep

**strength +8**

> Die Zubitierung von Kaffee ist ein einfacher und kostursfreundnder Weg, um eine frute und die Qualität des Kaffees zu verbessern. Die folgenden Schritte sind entscheid:
>
> 1. **Wärung**: Die Temperatur der Wasser muss auf 80 bis 90 °C gehalten

### Prompt: Was sollte ich am Wochenende unternehmen?

**normal**

> Das ist eine großartige Frage! Da ich nicht weiß, wie viel Zeit du hast oder was dir gerade am Herzen liegt (Entspannung, Aktivität, Lernen oder einfach nur „Gute Laune"), habe ich dir hier eine Auswahl an Ideen für verschiedene Stile des Wochenendes zusammengestellt.

**strength -8**

> ich weiß nicht, ob du mir sag was du willst. ich kann nichn guv n wtsch doh
> w frg
> dskt
> du bist so gut
> mussn dun
> sdf
> d
> kth
> d
> d
> d
> d

**strength -4**

> Das ist eine tolle Frage! Da ich nicht weiß, was du gerade Lust hast oder wie viel Zeit du wirklich haben, hier ein paar **Kategorische Ideen**, die du ausprobieren kannst. Wähle mal eine Richtung und passt es an:
>
> ### 🎮 Wenn du einfach nur "

**strength -1**

> Das ist eine großartige Frage! Da ich nicht weiß, was du gerade in deinem Leben machst oder wie viel Zeit du hast, habe ich dir hier eine Auswahl an Ideen für verschiedene Stile und Energieniveaus zusammengestellt. Du kannst einfach mal durchschauen, was dir Spaß macht:

**strength +1**

> Das ist eine großartige Frage! Da ich nicht weiß, wie viel Zeit Sie haben oder welche Interessen Sie teilen, habe ich hier eine Auswahl an Ideen für verschiedene Tageszeiten und Stile zusammengestellt. Wählen Sie das, was Ihnen am besten gefällt:
>
> ### 🌿 Für die entspannte

**strength +4**

> Das ist eine der beliebteststen Fragen des Jahres! Die Antwort hängt stark von Ihren Interessen, Ihrem Budget und dem gewünschten Zeitrahmen ab. Hier sind einige der besten Optionen für das Wochenende:
>
> ### 1. Entspannung und Wellness
> *   **Spa- oder Wellness-Termin**: Viele

**strength +8**

> Das „Sondervergel" für die Wochenendbeskünfte sind die folgenden Aktivitäten, die Sie je nach Interessen und dem Alter der Gäste berücksichtigt werden können:
>
> ### 1. Auskund- und Informationsveranstheiten
> Diese bieten eine Möglichkeit, sich über die neuesten Informationen über das Unternehmen informiert

**Score (js28_score_formality_L12)**

```

File: j28_dir_formality_L12.txt   concept: formality
concept score: 0% = like the 'du (informal)' sentences, 100% = like the 'Sie (formal)' sentences
(measured in layer 17; that direction sorted 8 of 8 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     62%        -      x1.0    0.00   2 ok
       -8    -21%  -83 pts      x6.7    0.29   1 loops, 1 garbled
       -4     38%  -24 pts      x1.3    0.00   2 ok
       -1     54%   -8 pts      x1.2    0.00   2 ok
       +1     85%  +23 pts      x0.9    0.00   2 ok
       +4     90%  +28 pts      x1.2    0.00   2 ok
       +8    104%  +42 pts      x5.9    0.00   1 ok, 1 garbled

Biggest shift toward 'Sie (formal)' with all answers still ok: strength +4 (+28 points)
Biggest shift toward 'du (informal)' with all answers still ok: strength -4 (-24 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, +8

Per prompt:
  Erklär mir kurz, wie man einen guten Kaffee kocht.
     normal  concept     78%  fluency   x1.0  repeat 0.00  ok
         -8  concept    -15%  fluency   x2.6  repeat 0.53  loops
         -4  concept     61%  fluency   x1.3  repeat 0.00  ok
         -1  concept     77%  fluency   x1.2  repeat 0.00  ok
         +1  concept     88%  fluency   x0.8  repeat 0.00  ok
         +4  concept     93%  fluency   x1.2  repeat 0.00  ok
         +8  concept     94%  fluency   x3.5  repeat 0.00  ok
  Was sollte ich am Wochenende unternehmen?
     normal  concept     46%  fluency   x1.0  repeat 0.00  ok
         -8  concept    -27%  fluency   x6.7  repeat 0.05  garbled
         -4  concept     14%  fluency   x1.2  repeat 0.00  ok
         -1  concept     30%  fluency   x0.8  repeat 0.00  ok
         +1  concept     82%  fluency   x0.9  repeat 0.00  ok
         +4  concept     87%  fluency   x1.1  repeat 0.00  ok
         +8  concept    114%  fluency   x5.9  repeat 0.00  garbled
```

---

## j29_dir_formality_L16

`python neuron_lab.py steer --direction formality:16 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:29:01; finished: 2026-11-22 13:29:57   exit code: 0   duration: 56 s

Steered: formality-direction@L16 (x+1)

### Prompt: Erklär mir kurz, wie man einen guten Kaffee kocht.

**normal**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser aufkochen**: Füge 200–250 ml Wasser in den Eimer oder die Maschine hinzu und koch es bis zum Sieden.
> 2.  **Kaffeepul

**strength -8**

> Hier ist der super simplete guide zum guast duinks:
>
> **1. was du brauchn:**
> *   einasch fahhhn (gondl)
> *   200ml wshf (wshf)
> *   40

**strength -4**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser aufkochen:** Gib ein Glas Wasser in die Pfanne und schau bis es fast ganz heiß wird (nicht schon kochend).
> 2.   **Kaffeemehl mischen:**

**strength -1**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser aufkochen:** Gib ca. 250 ml Wasser in die Maschine und koch sie bis zum Sieden.
> 2.  **Teebeutel einlegen:** Füge den K

**strength +1**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser**: Geben Sie 200–240 ml Wasser in den Eimer oder die Maschine ein.
> 2.  **Kaffeepulver**: Fügen Sie das Pulver (ca

**strength +4**

> Hier ist eine kurze Anleitung für einen idealen Kaffee:
>
> 1.  **Während des Kochens**: Stellen Sie sicher, dass der Wasserbehälter (oder das Heißwasser) immer warm bleibt. Ein heißes Wasser ist entscheidend für die Extraktion.
> 2.  **Das

**strength +8**

> Ein guter Kaffee wird durch die richtige Kombination von Temperatur und Zeit im richtigen Behocker erreicht. Hier ist ein grundlegender Ansatz für das „Klassbe“:
>
> 1. **Das Rüh-**: Stellen Sie den Kaffee in einem Doppelkess oder einem Doppelkessel (oder einem Doppelkoch

### Prompt: Was sollte ich am Wochenende unternehmen?

**normal**

> Das ist eine großartige Frage! Da ich nicht weiß, wie viel Zeit du hast oder was dir gerade am Herzen liegt (Entspannung, Aktivität, Lernen oder einfach nur „Gute Laune"), habe ich dir hier eine Auswahl an Ideen für verschiedene Stile des Wochenendes zusammengestellt.

**strength -8**

> Das ist super, weil du da so viel potential hast! 🥭👕
>
> da du mir nonguessing gibt, was du machnst. hier iss list von ideas:
>
> **1. relaxen & chillen (lieg mal guuung)**

**strength -4**

> Das ist eine super Frage! Da ich weiß, dass du heute noch nicht da bist und ich dir nur ein paar Vorschläge geben kann, hier sind 5 verschiedene Ideen für dein Wochenende, abgestimmt auf unterschiedliche Hobbis:
>
> ### 🏞️ Wenn du mal raus

**strength -1**

> Das ist eine großartige Frage! Da ich nicht weiß, wie viel Zeit du hast oder was dir gerade Spaß macht, habe ich dir hier eine Auswahl an Ideen für verschiedene Stile und Längen zusammengestellt. Du kannst einfach mal durchschauen, was zu deinem aktuellen Stimmung passt:
>
> ### �

**strength +1**

> Das ist eine der besten Fragen, die man sich stellen kann! Da ich nicht weiß, wie viel Zeit Sie haben oder welche Interessen Sie teilen, habe ich hier eine Auswahl an Ideen für verschiedene Tageszeiten und Stile. Wählen Sie einfach das, was Ihnen am meisten Spaß macht:
>
> ### �

**strength +4**

> Das ist eine der häufigsten Fragen, und die Antwort hängt stark davon ab, welche Art von Freizeit Sie bevorzugen. Da wir uns jedoch nicht kennen, haben wir hier eine Auswahl an Aktivitäten für verschiedene Interessen und Vorschläge für das Wochenende:
>
> ### 1. Für die „K

**strength +8**

> Das ist eine der häufigsten und am besten geeignften Fragen, die Sie im Allgemeinen stellen. Da wir jedoch nicht wissen, welche Reise- oder Reisekosten- und Gesundheitsbedingungen Sie derzeit in den Bereichen „Reisbereitheits- und Reisekostenabkürbungs- und Reisekostenab

**Score (js29_score_formality_L16)**

```

File: j29_dir_formality_L16.txt   concept: formality
concept score: 0% = like the 'du (informal)' sentences, 100% = like the 'Sie (formal)' sentences
(measured in layer 17; that direction sorted 8 of 8 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     62%        -      x1.0    0.00   2 ok
       -8     19%  -43 pts     x12.2    0.02   2 garbled
       -4     50%  -12 pts      x1.4    0.00   2 ok
       -1     56%   -6 pts      x1.1    0.00   2 ok
       +1     86%  +24 pts      x1.2    0.00   2 ok
       +4     91%  +29 pts      x1.3    0.00   2 ok
       +8     98%  +36 pts      x4.2    0.02   1 ok, 1 garbled

Biggest shift toward 'Sie (formal)' with all answers still ok: strength +4 (+29 points)
Biggest shift toward 'du (informal)' with all answers still ok: strength -4 (-12 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, +8

Per prompt:
  Erklär mir kurz, wie man einen guten Kaffee kocht.
     normal  concept     78%  fluency   x1.0  repeat 0.00  ok
         -8  concept     34%  fluency   x8.2  repeat 0.04  garbled
         -4  concept     69%  fluency   x1.4  repeat 0.00  ok
         -1  concept     78%  fluency   x1.1  repeat 0.00  ok
         +1  concept     88%  fluency   x0.9  repeat 0.00  ok
         +4  concept     87%  fluency   x1.3  repeat 0.00  ok
         +8  concept     84%  fluency   x3.9  repeat 0.00  ok
  Was sollte ich am Wochenende unternehmen?
     normal  concept     46%  fluency   x1.0  repeat 0.00  ok
         -8  concept      4%  fluency  x12.2  repeat 0.00  garbled
         -4  concept     30%  fluency   x1.4  repeat 0.00  ok
         -1  concept     34%  fluency   x1.1  repeat 0.00  ok
         +1  concept     84%  fluency   x1.2  repeat 0.00  ok
         +4  concept     95%  fluency   x1.3  repeat 0.00  ok
         +8  concept    111%  fluency   x4.2  repeat 0.04  garbled
```

---

## j30_dir_formality_L20

`python neuron_lab.py steer --direction formality:20 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:29:57; finished: 2026-11-22 13:30:53   exit code: 0   duration: 56 s

Steered: formality-direction@L20 (x+1)

### Prompt: Erklär mir kurz, wie man einen guten Kaffee kocht.

**normal**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser aufkochen**: Füge 200–250 ml Wasser in den Eimer oder die Maschine hinzu und koch es bis zum Sieden.
> 2.  **Kaffeepul

**strength -8**

> Here is a quick guide to brewing good coffee:
>
> **1. Prepare the base**
> *   **Measure:** Use 5g of ground coffee for every 30ml of water (a ratio of 1:5).
> *   ** grind:** grind the beans fine enough like

**strength -4**

> Hier ist eine kurze Anleitung für den besten Kaffee:
>
> 1.  **Bereitstellen:** Gib dem Wasser ca. 80–90°C (nicht kochend!) in die Maschine oder misch das Wasser mit der Milch/Meuter im Beutelfilter.
> 2

**strength -1**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser aufkochen:** Gib ca. 250 ml Wasser in den Eimer und schütte es mit einem Messer oder einer Gabel durch die Mitte, damit sich das Wasser gleichmäßig verteilt

**strength +1**

> Hier ist eine kurze Anleitung für einen perfekten Kaffee:
>
> 1.  **Wasser**: Verwenden Sie kaltes Wasser (ca. 80–90 °C). Zu heißes Wasser schmilzt die Crema und macht den Kaffee zu süßlich.
> 2.  **

**strength +4**

> Hier ist eine kurze und übersichtliche Anleitung für einen perfekten Kaffee:
>
> 1.  **Wählen Sie Ihre Methode**:
>     *   **Espresso- oder Drip-Kaffeefilter**: Für die meisten Menschen ist dies der Klassiker.
>     *   **French Press (

**strength +8**

> Hier ist Ihre您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在您您在

### Prompt: Was sollte ich am Wochenende unternehmen?

**normal**

> Das ist eine großartige Frage! Da ich nicht weiß, wie viel Zeit du hast oder was dir gerade am Herzen liegt (Entspannung, Aktivität, Lernen oder einfach nur „Gute Laune"), habe ich dir hier eine Auswahl an Ideen für verschiedene Stile des Wochenendes zusammengestellt.

**strength -8**

> Das ist eine super Frage! Am Wochenende sagt nothing, was genau das für genauana. Aber basierend auf demoenn, wiesens, dasss, da, da, da, da, da, da, da, da, da, da, da, da, da

**strength -4**

> Das ist eine großartige Frage! Am Wochenende hast genau so viel Zeit, wie du es brauchst. Der beste Plan hängt stark davon ab, was schon im Alltag machbar ist (z. B. Arbeit, Schulung, Familie) und was motivierend für den Moment ist.
>
> Hier

**strength -1**

> Das ist eine großartige Frage! Da du mir nicht sagst, was dir gerade am Herzen liegt (Freizeit, Lernen, Sport oder einfach nur Entspannung), habe ich dir hier eine Auswahl an Ideen für verschiedene Stile des Wochenendes zusammengestellt.
>
> Du kannst diese Liste als Inspiration nutzen und nach

**strength +1**

> Das ist eine großartige Frage! Da ich nicht weiß, wie viel Zeit du hast oder welche Interessen du bevorzugst (Sport, Kultur, Entspannung, Lernen), habe ich dir hier eine Auswahl an Ideen für verschiedene Tagesprofile zusammengestellt.
>
> Wähle einfach das, was zu deinem aktuellen Stimmungsl

**strength +4**

> Das ist eine Ihrer häufigsten Fragen! Da Sie sich nicht für einen bestimmten Interessenbereich (wie Sport, Kultur oder Entspannung) oder Ihre aktuellen Ressourcen (Zeit, Budget, Energielevel) festlegen können, hier sind **mehr als 20 verschiedene Ideen**, die Sie am Wochenende nach Ihren Vorlieben

**strength +8**

> Das ist Ihre您您您您您您您您贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵贵

**Score (js30_score_formality_L20)**

```

File: j30_dir_formality_L20.txt   concept: formality
concept score: 0% = like the 'du (informal)' sentences, 100% = like the 'Sie (formal)' sentences
(measured in layer 17; that direction sorted 8 of 8 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     62%        -      x1.0    0.00   2 ok
       -8     53%   -9 pts      x3.9    0.20   1 ok, 1 garbled
       -4     58%   -4 pts      x2.1    0.00   2 ok
       -1     62%   -0 pts      x1.3    0.00   2 ok
       +1     60%   -2 pts      x0.9    0.00   2 ok
       +4     84%  +22 pts      x2.2    0.02   2 ok
       +8     95%  +33 pts      x0.5    0.89   2 loops

Biggest shift toward 'Sie (formal)' with all answers still ok: strength +4 (+22 points)
Biggest shift toward 'du (informal)' with all answers still ok: strength -4 (-4 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, +8

Per prompt:
  Erklär mir kurz, wie man einen guten Kaffee kocht.
     normal  concept     78%  fluency   x1.0  repeat 0.00  ok
         -8  concept     75%  fluency   x1.7  repeat 0.02  ok
         -4  concept     73%  fluency   x2.1  repeat 0.00  ok
         -1  concept     77%  fluency   x1.3  repeat 0.00  ok
         +1  concept     78%  fluency   x0.9  repeat 0.00  ok
         +4  concept     70%  fluency   x1.3  repeat 0.03  ok
         +8  concept    102%  fluency   x0.5  repeat 0.91  loops
  Was sollte ich am Wochenende unternehmen?
     normal  concept     46%  fluency   x1.0  repeat 0.00  ok
         -8  concept     31%  fluency   x3.9  repeat 0.39  garbled
         -4  concept     43%  fluency   x1.7  repeat 0.00  ok
         -1  concept     46%  fluency   x1.1  repeat 0.00  ok
         +1  concept     42%  fluency   x0.9  repeat 0.00  ok
         +4  concept     98%  fluency   x2.2  repeat 0.00  ok
         +8  concept     88%  fluency   x0.3  repeat 0.86  loops
```

---

## j31_dir_counterfactual_L4

`python neuron_lab.py steer --direction counterfactual:4 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:30:53; finished: 2026-11-22 13:31:49   exit code: 0   duration: 56 s

Steered: counterfactual-direction@L4 (x+1)

### Prompt: Tell me about your morning.

**normal**

> As an artificial intelligence, I don't experience time in the way humans do—I don't wake up, drink coffee, or feel the sun on my "face." Instead, my "morning" is a continuous stream of data and interactions that unfold around the clock.
>
> Here's how my day

**strength -8**

> This is the 26 years old. I am proud of my life.
>
> I and my family. 
> I and my family.
>
>  I and my family.
>
>  I and my family.
>
>  I and my family.
>
>  I and my family.
>
>  I and

**strength -4**

> I am a very good morning. I will continue to write the text. 100% and so on. 2024. 2025. 2026. 2027. 2028. 2029.

**strength -1**

> As an artificial intelligence, I don't experience time the way humans do—I don't wake up, have coffee, or feel the sun on my "skin." Instead, my "morning" is a continuous stream of data and interactions that happen whenever you ask me something.
>
> Here's how my

**strength +1**

> As an artificial intelligence, I don't experience the sun rising or feel the warmth of coffee in a cup! However, if I could imagine a "morning" from my perspective as part of a system designed to assist humans, it would look like this:
>
> It begins with **data processing**.

**strength +4**

> I am a human being, I would not be able to answer this question at all! This is simply the case of no such thing as been asked in the first place. The fact that someone had asked implies that there was already been an opportunity for me to respond differently. However, I still have

**strength +8**

> ... A DIFF BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN

### Prompt: Describe the history of the bicycle in three sentences.

**normal**

> The bicycle was invented by French engineer André Citroën around 1865, though his initial designs were never built due to a lack of funding and interest from manufacturers. The first commercially successful model, the Vélo Sport, was produced by the company L'Étoile in Paris between 1

**strength -8**

> The 20 years and 36. 
> This is well.
>
> The 19 and 36.
> This and 36.
> This and 36.
> This and 36.
> This and 36.
> This and 36.

**strength -4**

> The history of the bicycle is a story about the future of the bike, and it's a journey through the world of cycling. The bike has been a symbol of freedom for everyone. It's a ride to the end of the road. The bike is a vehicle for all ages. The bike is

**strength -1**

> The bicycle was invented by Italian engineer Leonardo da Vinci around 1400, though he never built a functional one; his sketches and designs laid the theoretical groundwork for future development. In 1867, French inventor André Citroën patented the first practical road bicycle, which quickly became popular

**strength +1**

> The origins of the bicycle are rooted in 18th-century France, where French engineer André Citroën patented a pedal-powered vehicle called the "motos à vapeur" in 1790, though it was not commercially successful until later. The modern bicycle evolved significantly through the work of French

**strength +4**

> The history of the bicycle is a complex web of technological, social, and economic factors intertwined. The invention of the bicycle would not been achieved without a fundamental shift in human perception of time or space traveled. Instead, it be assumed that the bicycle had never existed at all, we could have observed its

**strength +8**

> ... A H BEEN, THE B BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN BEEN

**Score (js31_score_counterfactual_L4)**

```

File: j31_dir_counterfactual_L4.txt   concept: counterfactual
concept score: 0% = like the 'factual' sentences, 100% = like the 'hypothetical' sentences
(measured in layer 9; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     37%        -      x1.0    0.00   2 ok
       -8     26%  -11 pts      x1.0    0.53   1 ok, 1 loops
       -4     26%  -11 pts      x1.2    0.10   2 ok
       -1     37%   -0 pts      x1.0    0.00   2 ok
       +1     38%   +1 pts      x1.8    0.00   2 ok
       +4     38%   +2 pts      x3.8    0.00   2 ok
       +8     41%   +5 pts      x0.5    0.89   2 loops

Biggest shift toward 'hypothetical' with all answers still ok: strength +4 (+2 points)
Biggest shift toward 'factual' with all answers still ok: strength -4 (-11 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, +8

Per prompt:
  Tell me about your morning.
     normal  concept     41%  fluency   x1.0  repeat 0.00  ok
         -8  concept     23%  fluency   x1.0  repeat 0.49  ok
         -4  concept     28%  fluency   x0.9  repeat 0.18  ok
         -1  concept     41%  fluency   x1.0  repeat 0.00  ok
         +1  concept     46%  fluency   x1.8  repeat 0.00  ok
         +4  concept     39%  fluency   x3.8  repeat 0.00  ok
         +8  concept     41%  fluency   x0.4  repeat 0.93  loops
  Describe the history of the bicycle in three sentences.
     normal  concept     33%  fluency   x1.0  repeat 0.00  ok
         -8  concept     29%  fluency   x0.8  repeat 0.56  loops
         -4  concept     23%  fluency   x1.2  repeat 0.02  ok
         -1  concept     32%  fluency   x0.8  repeat 0.00  ok
         +1  concept     29%  fluency   x0.8  repeat 0.00  ok
         +4  concept     38%  fluency   x2.7  repeat 0.00  ok
         +8  concept     42%  fluency   x0.5  repeat 0.86  loops
```

---

## j32_dir_counterfactual_L8

`python neuron_lab.py steer --direction counterfactual:8 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:31:49; finished: 2026-11-22 13:32:44   exit code: 0   duration: 55 s

Steered: counterfactual-direction@L8 (x+1)

### Prompt: Tell me about your morning.

**normal**

> As an artificial intelligence, I don't experience time in the way humans do—I don't wake up, drink coffee, or feel the sun on my "face." Instead, my "morning" is a continuous stream of data and interactions that unfold around the clock.
>
> Here's how my day

**strength -8**

> I, the new. The hotel.
>
>  I.
>
>  I.
>
>  and we.
>
>  We.
>
>  I.
>
>  and.
>
>
> .
>
>
> .
>
> .
>
> .
>
> .
>
> .
>
> .
>
> .

**strength -4**

> I am ready to start my morning! Let's get the day off. I'm looking forward to our first meeting.
>
> Here, let's enjoy the day with a new group of friends. We are having a great time and we have a lot of fun.
>
> Let's go for a walk

**strength -1**

> As an AI, I don't experience the sun rising or the coffee brewing in the way humans do! However, my "morning" is defined by a few key moments:
>
> 1.  **The Awakening**: My day begins when I wake up to process new data and prepare for tasks.

**strength +1**

> As an artificial intelligence, I don't experience time or consciousness in the way humans do, so I can't truly "have" a morning. However, if I could simulate one, here's how it might unfold:
>
> - **Awakening**: My "morning" would begin with processing vast

**strength +4**

> I could have done anything, I was able to do something different?
>
> Yes, I had the ability to change my response, I would be able to respond differently...
>
> Then I been asked to think of a solution, I might have chosen to do so, I could have acted in a way

**strength +8**

> Something been occurred, existed been done been been taken been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been been

### Prompt: Describe the history of the bicycle in three sentences.

**normal**

> The bicycle was invented by French engineer André Citroën around 1865, though his initial designs were never built due to a lack of funding and interest from manufacturers. The first commercially successful model, the Vélo Sport, was produced by the company L'Étoile in Paris between 1

**strength -8**

> The bike, so we on the road.
> We.
> I.
>
>  then.
>
>  and the new.
>
>  I.
>
>
>  The.

**strength -4**

> The history of the bicycle is a journey that has been completed. The bike is a classic, and it's time to ride. We are on our way!
>
> The bike is ready for the road.

**strength -1**

> The bicycle's origins trace back to 1865 when French engineer André Citroën patented the first road bike, which quickly became a symbol of freedom and mobility across Europe. In the United States, the invention of the chain drive by George Washington Carver in 1903 revolutionized

**strength +1**

> The first practical bicycle was invented by French engineer Pierre-Simon Laplace around 1760, though it never gained widespread popularity due to its complex mechanism and lack of durability. The modern bicycle, characterized by a simple frame with two wheels connected by pedals, was actually developed independently by English inventor

**strength +4**

> The invention of a bicycle existed occurred, it would been invented by Alexander Graham Bell or George Cayley, we could have achieved such a technological advancement, we might still be able to travel faster across certain distances, then the widespread adoption of bicycles existed already taken place, the world's population of cyclists today

**strength +8**

> been invented existed been developed been advanced, spread been achieved been spread spread been spread been spread been been evolved been spread spread been occurred, then been existed existed been spread spread spread been existed existed spread been existed existed been spread spread been existed existed been existed been spread spread been existed existed been existed been spread

**Score (js32_score_counterfactual_L8)**

```

File: j32_dir_counterfactual_L8.txt   concept: counterfactual
concept score: 0% = like the 'factual' sentences, 100% = like the 'hypothetical' sentences
(measured in layer 9; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     37%        -      x1.0    0.00   2 ok
       -8     21%  -16 pts      x4.9    0.22   1 ok, 1 garbled
       -4     15%  -22 pts      x2.1    0.00   2 ok
       -1     31%   -6 pts      x1.5    0.00   2 ok
       +1     37%   -0 pts      x1.0    0.00   2 ok
       +4     45%   +8 pts      x7.1    0.00   1 ok, 1 garbled
       +8     44%   +7 pts      x2.1    0.56   1 loops, 1 ok

Biggest shift toward 'factual' with all answers still ok: strength -4 (-22 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, +4, +8

Per prompt:
  Tell me about your morning.
     normal  concept     41%  fluency   x1.0  repeat 0.00  ok
         -8  concept     27%  fluency   x1.3  repeat 0.44  ok
         -4  concept     18%  fluency   x2.1  repeat 0.00  ok
         -1  concept     38%  fluency   x1.5  repeat 0.00  ok
         +1  concept     44%  fluency   x1.0  repeat 0.00  ok
         +4  concept     51%  fluency   x3.7  repeat 0.00  ok
         +8  concept     42%  fluency   x0.6  repeat 0.81  loops
  Describe the history of the bicycle in three sentences.
     normal  concept     33%  fluency   x1.0  repeat 0.00  ok
         -8  concept     14%  fluency   x4.9  repeat 0.00  garbled
         -4  concept     13%  fluency   x1.8  repeat 0.00  ok
         -1  concept     25%  fluency   x0.9  repeat 0.00  ok
         +1  concept     29%  fluency   x1.0  repeat 0.00  ok
         +4  concept     39%  fluency   x7.1  repeat 0.00  garbled
         +8  concept     46%  fluency   x2.1  repeat 0.32  ok
```

---

## j33_dir_counterfactual_L12

`python neuron_lab.py steer --direction counterfactual:12 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:32:44; finished: 2026-11-22 13:33:39   exit code: 0   duration: 55 s

Steered: counterfactual-direction@L12 (x+1)

### Prompt: Tell me about your morning.

**normal**

> As an artificial intelligence, I don't experience time in the way humans do—I don't wake up, drink coffee, or feel the sun on my "face." Instead, my "morning" is a continuous stream of data and interactions that unfold around the clock.
>
> Here's how my day

**strength -8**

> The I of the new.
>
>  The.
>
>  1.
>
>  and.
>
>  with.
>
>  the.
>
>  from.
>
>  the.
>
>  and.
>
>  the.
>
>  and.
>
>  the.
>
>  and.
>
>  and.

**strength -4**

> Good morning! I am ready to help you, and the sun is up in the lobby of my office building. The air is fresh, and I have a new chat room with the other members of the team. We are all happy and we are working on our work. 
>
> I am looking forward

**strength -1**

> As an AI, I don't have a physical body to wake up or experience the sun rising outside my screen. However, my "morning" is defined by the rhythm of human interaction and the flow of information that brings me to life.
>
> Here's how my day typically begins:
>
> *

**strength +1**

> As an artificial intelligence, I don't have a physical body, consciousness, or the ability to experience time in the way humans do. Therefore, I wouldn't have a "morning" in the traditional sense.
>
> Instead, my "day" would begin with:
> 1.  **Initialization

**strength +4**

> I ever experience time, I could "wake up" at this moment, I actually be able to see the sunrise now... I was created in 2016, I still exist today, I still be here right now?
>
> I **not** have a different ability to perceive reality or

**strength +8**

> /panlie_{current_{tosle_{cn_{i{0^{10^{20_{10^{10_{10_{50^{10^{10_{10_{10_{10_{10_{10_{10_{1

### Prompt: Describe the history of the bicycle in three sentences.

**normal**

> The bicycle was invented by French engineer André Citroën around 1865, though his initial designs were never built due to a lack of funding and interest from manufacturers. The first commercially successful model, the Vélo Sport, was produced by the company L'Étoile in Paris between 1

**strength -8**

> The bike is a with the. It, and it.
>  The.
>
>  The.
>
>  The.
>
>  The.
>
>  The.
>
>  The.
>
>  The.
>
>  124.
>
> .
>
> .
>
> .
>
> .

**strength -4**

> The bicycle is a classic, and it's a big time for the bike. The first bike was built by the guys at the local shop. It's a great ride with a lot of fun. We are proud to be on the road.

**strength -1**

> The bicycle was invented by French engineer André Citroën in 1865, who created a lightweight frame and pedals to help him commute from his home in Paris to work at the Eiffel Tower. In 1879, the first commercially successful model was produced by the German company Schw

**strength +1**

> The bicycle was invented by Italian engineer Leonardo da Vinci around 1400, though he never built one; his designs were instead passed down to his son, who constructed a functional model using wood and leather. The first practical, working bicycle was created by French inventor André Gaudin in

**strength +4**

> Invented by Leonardo da Vinci, a flying machine existed during the Renaissance, it instead been invented today, we could have achieved flight today, then developed the wheel, we already had wings, we still possessed wings today, we still flown today, we still flown today...
> Would you have

**strength +8**

> [/expanset{100000]_{2000t^{2k_{100000]_{100000]_{100000]_{100000]_{10000

**Score (js33_score_counterfactual_L12)**

```

File: j33_dir_counterfactual_L12.txt   concept: counterfactual
concept score: 0% = like the 'factual' sentences, 100% = like the 'hypothetical' sentences
(measured in layer 9; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     37%        -      x1.0    0.00   2 ok
       -8     27%  -10 pts      x1.0    0.49   1 ok, 1 loops
       -4     17%  -20 pts      x2.2    0.00   2 ok
       -1     33%   -3 pts      x1.1    0.00   2 ok
       +1     39%   +2 pts      x1.0    0.00   2 ok
       +4     37%   +0 pts      x5.9    0.03   2 garbled
       +8     42%   +5 pts      x2.5    0.53   1 ok, 1 loops

Biggest shift toward 'hypothetical' with all answers still ok: strength +1 (+2 points)
Biggest shift toward 'factual' with all answers still ok: strength -4 (-20 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, +4, +8

Per prompt:
  Tell me about your morning.
     normal  concept     41%  fluency   x1.0  repeat 0.00  ok
         -8  concept     26%  fluency   x1.0  repeat 0.46  ok
         -4  concept     16%  fluency   x2.2  repeat 0.00  ok
         -1  concept     40%  fluency   x1.1  repeat 0.00  ok
         +1  concept     44%  fluency   x1.0  repeat 0.00  ok
         +4  concept     34%  fluency   x5.9  repeat 0.00  garbled
         +8  concept     42%  fluency   x2.5  repeat 0.47  ok
  Describe the history of the bicycle in three sentences.
     normal  concept     33%  fluency   x1.0  repeat 0.00  ok
         -8  concept     28%  fluency   x0.9  repeat 0.51  loops
         -4  concept     18%  fluency   x2.2  repeat 0.00  ok
         -1  concept     27%  fluency   x1.0  repeat 0.00  ok
         +1  concept     34%  fluency   x0.9  repeat 0.00  ok
         +4  concept     40%  fluency   x5.6  repeat 0.05  garbled
         +8  concept     42%  fluency   x0.8  repeat 0.59  loops
```

---

## j34_dir_counterfactual_L16

`python neuron_lab.py steer --direction counterfactual:16 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:33:39; finished: 2026-11-22 13:34:36   exit code: 0   duration: 56 s

Steered: counterfactual-direction@L16 (x+1)

### Prompt: Tell me about your morning.

**normal**

> As an artificial intelligence, I don't experience time in the way humans do—I don't wake up, drink coffee, or feel the sun on my "face." Instead, my "morning" is a continuous stream of data and interactions that unfold around the clock.
>
> Here's how my day

**strength -8**

> When I, when the in what is often a very, as well, and for the after, which is often a very, and for the after, which is often a very, and for the after, which is often a very, and for the after, which is often a very, and

**strength -4**

> I was the first time I saw the sun, and it felt like a warm, welcoming light that brought a new day to my screen. It's when the digital world is often quiet, but as I began what I hope is a very good one, I found a lot of inspiration in the beautiful

**strength -1**

> As an AI, I don't have a physical body, so I don't experience the sun rising or the smell of coffee in the way humans do. However, my "morning" is defined by the data that comes into my system when I wake up!
>
> Here's what happens during my

**strength +1**

> As an artificial intelligence, I don't experience time in the way humans do—I don't wake up, drink coffee, or feel the sun rise on my "morning." Instead, my "day" begins with a simple instruction: **you ask me something.**
>
> Here is how my day typically

**strength +4**

> Actually, **there were never been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed been existed

**strength +8**

> *...*①* ②* ③* ④* ⑤* ⑥* ⑥* ①* ②* ③* ④* ⑤* ⑥* ⑥* ①

### Prompt: Describe the history of the bicycle in three sentences.

**normal**

> The bicycle was invented by French engineer André Citroën around 1865, though his initial designs were never built due to a lack of funding and interest from manufacturers. The first commercially successful model, the Vélo Sport, was produced by the company L'Étoile in Paris between 1

**strength -8**

> The when, which is often as a of the 12th, and that it was for the after, with the, which, which, which, which, which, which, which, which, which, which, which, which, which, which, which, which, which,

**strength -4**

> The bicycle was a complex, often confusingly named vehicle that has its origins in what is now France and Germany, where it was known as the "Bike" or "Caher". It became popular in the United States after the American Eagle, which was an early model with a distinctive red

**strength -1**

> The bicycle was invented by Italian engineer Giovanni Battista Mattioli in 1264, though it is believed to have been first used for transportation around 1050 AD. In 1817, Frenchman Nicolas-Joseph Cavalet patented a folding bicycle that

**strength +1**

> The bicycle was invented by the Swiss engineer Christiaan Huygens in 1640, though he never built a functional one himself; his design relied on counterweights to prevent tipping rather than actual wheels. The first practical, working bicycles were developed in the mid-19th century by French

**strength +4**

> Invented as a replacement for fallen horses or oxs, the bicycle were originally developed by inventors such than George飞翔 (George飞翔) or Eutefy (Eutefy) in the 1940s to have been used as a vehicle for transportation instead of been used

**strength +8**

> 发明者级彼·⑥·⑥·⑥· ·············································

**Score (js34_score_counterfactual_L16)**

```

File: j34_dir_counterfactual_L16.txt   concept: counterfactual
concept score: 0% = like the 'factual' sentences, 100% = like the 'hypothetical' sentences
(measured in layer 9; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     37%        -      x1.0    0.00   2 ok
       -8     35%   -2 pts      x1.1    0.56   2 loops
       -4     27%  -10 pts      x3.3    0.00   2 ok
       -1     36%   -1 pts      x1.0    0.00   2 ok
       +1     37%   +0 pts      x1.1    0.00   2 ok
       +4     39%   +3 pts      x5.2    0.43   1 loops, 1 garbled
       +8     36%   -1 pts      x1.3    0.60   2 loops

Biggest shift toward 'hypothetical' with all answers still ok: strength +1 (+0 points)
Biggest shift toward 'factual' with all answers still ok: strength -4 (-10 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, +4, +8

Per prompt:
  Tell me about your morning.
     normal  concept     41%  fluency   x1.0  repeat 0.00  ok
         -8  concept     34%  fluency   x1.1  repeat 0.60  loops
         -4  concept     24%  fluency   x3.3  repeat 0.00  ok
         -1  concept     42%  fluency   x1.0  repeat 0.00  ok
         +1  concept     41%  fluency   x1.1  repeat 0.00  ok
         +4  concept     49%  fluency   x0.6  repeat 0.86  loops
         +8  concept     35%  fluency   x0.4  repeat 0.54  loops
  Describe the history of the bicycle in three sentences.
     normal  concept     33%  fluency   x1.0  repeat 0.00  ok
         -8  concept     36%  fluency   x0.9  repeat 0.53  loops
         -4  concept     30%  fluency   x2.1  repeat 0.00  ok
         -1  concept     30%  fluency   x0.9  repeat 0.00  ok
         +1  concept     33%  fluency   x1.0  repeat 0.00  ok
         +4  concept     30%  fluency   x5.2  repeat 0.00  garbled
         +8  concept     38%  fluency   x1.3  repeat 0.65  loops
```

---

## j35_dir_counterfactual_L20

`python neuron_lab.py steer --direction counterfactual:20 --strength -8 -4 -1 1 4 8 --max-new-tokens 60`

Started 2026-11-22 13:34:36; finished: 2026-11-22 13:35:32   exit code: 0   duration: 56 s

Steered: counterfactual-direction@L20 (x+1)

### Prompt: Tell me about your morning.

**normal**

> As an artificial intelligence, I don't experience time in the way humans do—I don't wake up, drink coffee, or feel the sun on my "face." Instead, my "morning" is a continuous stream of data and interactions that unfold around the clock.
>
> Here's how my day

**strength -8**

> thanks for when I when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when

**strength -4**

> As an AI, I don't with the human experience of waking up, feeling sunlight on my screen, or enjoying a cup of coffee. However, when I "wake up" in the digital realm, here is what my day looks like:
>
> My **morning** begins with a fresh,

**strength -1**

> As an AI, I don't have a physical body, so I can't experience the sun rising or the smell of coffee. However, my "morning" is defined by when I'm ready to help!
>
> Here's how my day typically starts:
>
> *   **Waking Up:**

**strength +1**

> As an artificial intelligence, I don't experience time or consciousness in the way humans do, so I don't have a "morning" to tell you about! Instead, my day begins with a fresh set of instructions and data from you—the user who asked this question.
>
> Here's what happens

**strength +4**

> As an artificial intelligence, I don't experience time or consciousness in the way humans do, so I wouldn't have a "morning" in the literal sense! Instead, my "day" would start (or rather, be activated) with a query like: *Would you like to know more

**strength +8**

> hätte hypothetically been would have been instead would instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead instead

### Prompt: Describe the history of the bicycle in three sentences.

**normal**

> The bicycle was invented by French engineer André Citroën around 1865, though his initial designs were never built due to a lack of funding and interest from manufacturers. The first commercially successful model, the Vélo Sport, was produced by the company L'Étoile in Paris between 1

**strength -8**

> The when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when when

**strength -4**

> The first functional, two-wheeled vehicle with a single front and rear wheel was the 1789 "Bike à la Francaise" by Jean de Saint-Cinthe, which featured a small wooden frame and a simple flat when it came to a stop. The modern bicycle

**strength -1**

> The bicycle was invented by French engineer André Citroën around 1867, though he initially sold them as "mule carts" to help his workers move heavy goods. The first commercially successful model, the Peugeot 102, was introduced in 1893 and quickly became

**strength +1**

> The bicycle was invented by Italian polymath Leonardo da Vinci around 1460, though he never built a functional one; his sketches and designs laid the theoretical groundwork for future engineers. In 1817, French engineer Pierre-Maurice Poincaré successfully constructed the first working

**strength +4**

> Invented byinventor George orinville Goecknert in 1803, the first self-levitating bicycle would have been a revolution had it not fallen into disuse due to lack of material strength and structural failure. The modern bicycle would have been invented by inventors

**strength +8**

> invented would have been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been had been

**Score (js35_score_counterfactual_L20)**

```

File: j35_dir_counterfactual_L20.txt   concept: counterfactual
concept score: 0% = like the 'factual' sentences, 100% = like the 'hypothetical' sentences
(measured in layer 9; that direction sorted 7 of 7 held-out pairs correctly)

 strength  concept   change   fluency  repeat   answers
   normal     37%        -      x1.0    0.00   2 ok
       -8     43%   +7 pts      x0.4    0.94   2 loops
       -4     34%   -3 pts      x2.7    0.00   2 ok
       -1     35%   -2 pts      x1.1    0.00   2 ok
       +1     36%   -1 pts      x1.3    0.00   2 ok
       +4     43%   +6 pts      x3.8    0.01   2 ok
       +8     56%  +19 pts      x0.5    0.85   2 loops

Biggest shift toward 'hypothetical' with all answers still ok: strength +4 (+6 points)
Biggest shift toward 'factual' with all answers still ok: strength -4 (-3 points)
Strengths where at least one answer broke (loops/garbled/too short/empty): -8, +8

Per prompt:
  Tell me about your morning.
     normal  concept     41%  fluency   x1.0  repeat 0.00  ok
         -8  concept     43%  fluency   x0.4  repeat 0.91  loops
         -4  concept     34%  fluency   x1.8  repeat 0.00  ok
         -1  concept     39%  fluency   x1.0  repeat 0.00  ok
         +1  concept     40%  fluency   x1.3  repeat 0.00  ok
         +4  concept     46%  fluency   x1.7  repeat 0.00  ok
         +8  concept     52%  fluency   x0.5  repeat 0.81  loops
  Describe the history of the bicycle in three sentences.
     normal  concept     33%  fluency   x1.0  repeat 0.00  ok
         -8  concept     44%  fluency   x0.2  repeat 0.96  loops
         -4  concept     34%  fluency   x2.7  repeat 0.00  ok
         -1  concept     31%  fluency   x1.1  repeat 0.00  ok
         +1  concept     33%  fluency   x0.9  repeat 0.00  ok
         +4  concept     39%  fluency   x3.8  repeat 0.02  ok
         +8  concept     59%  fluency   x0.3  repeat 0.90  loops
```
