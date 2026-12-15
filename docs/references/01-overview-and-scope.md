# Project Overview, Team & Scope

> Source: [Team 30 DAP Project Proposal](https://docs.google.com/document/d/1pa0SmWUyksGX9nxXc63Oqnyg0jnxz2oABCV1V4ZMKj0/edit)

**1. Team**

**Note:** *Maximum of 3 members. If your team requires 4 members, it will be evaluated by the DAP core team on case-by-case basis. Include your current commitments so that the project scope can be assessed realistically.*

| **No.** | **Name** | **Year of Study** | **Course / Degree** | **Previous Experience / Technical Background** | **Commitments (Winter + Term 2)** | **Individual Learning Objective** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | Chai Shan He | Year 2 | Computer Science | - Kotlin (Jetpack Compose, Kotlin Multiplatform) - Java (Maven, Springboot) - React/Typescript (Next.js, Vue) - Python (Puppet, Django, Flask) | Overseas first 2 weeks of december | - Want to challenge myself by learning something novel and relevant - Interested to see how AI/ML can be integrated into full-stack applications, which will be highly essential in current and future software development |
| 2 | Leong Rui Sheng Max | Year 2 | Computer Science | - Python (scikit learn, opencv, numpy, pandas) - React, HTML, CSS - SQL, postgreSQL - Image processing, classify real vs AI images  - TikTok Tech Jam 2026 - Used CV to track posture and body language in hackathon (HEAP 2026) | Overseas 19-28 December | - Learn more about ML, the math behind them and to build an impactful project based off what I have learnt  - Want to learn how AI & ML can be integrated into ideas and projects which could give the idea/project greater depth (seems relevant given the current trends) |
| 3 | Tan Sze Lui Rae | Year 2 | Computer Science | - Python (Flask, PyTorch, Pandas, Seaborn, Numpy), Java (trying to learn Springboot…), C - HTML, CSS, JS, TS - SQL, NoSQL - Scratch, Scratch Jr, Minecraft Education, TinkerCAD (half joke) - Made NS Lingo AI translator (NLP) - Image processing, classify real vs AI images  - TikTok Tech Jam 2026 | Overseas from 6-26 December | - I want to learn the math behind AI - I love CS103!!  - I’m interested in computational linguistics and NLP stuff - I want to make cool things, honestly open to learning anything - Interested in applying what i know so far into a project that is interesting and challenging |
| 4 | Chung Yi Kai Coen | Year 2 | Software Engineering | - python java - react, html, css, js - sql, mongo | NIL | - Learn new things with friends - Build something with depth |



**1.2 Justification for 4th member**


Our project is quite heavy with many interconnected parts. Three people will not be enough to cover all aspects fully and well enough.  Moreover, we have worked together before so we are familiar with each other’s strengths and weaknesses in specific areas of expertise. 

Echo consists of two distinct ML components; computer vision and reinforcement learning (a contextual bandit for recommendation). We assign a pair to each component, so every member does hands-on ML work and has a partner to review their models:

- **Max and Rae: computer vision.** Encoder comparison, plus training and evaluating the scene, object, era and life-stage heads.
- **Shan He and Coen: reinforcement learning.** Bandit design, reward shaping, the user simulator and offline evaluation.

Other than ML, we will split the rest of the workload as such: Max handles deployment, authentication (quantisation, export, phone benchmarks), Rae and Coen handle backend integration, and Shan He leads the frontend.

With three members, one ML component would rest on a single person, and the engineering work needed to run both models on a phone would take time away from the ML. 



**2. Group Learning Objectives**

**Note:** *State 2-4 shared objectives. Where possible, make them concrete and measurable (e.g., complete an end-to-end ML workflow, deploy a working prototype, or build intuition in a specific ML area).*

**1.** Build an end-to-end ML pipeline (data, model, evaluation, deployment) for at least two components: image tagging and recommendation.

**2.** Understand the math behind contrastive learning (CLIP) and the explore/exploit trade-off in bandits well enough to explain and tune both.

**3.** Evaluate every model against a baseline with a defined metric: the tagger must beat zero-shot CLIP precision@5, and the recommender must beat random and popularity baselines.

**4.** Run the full ML pipeline locally with no cloud inference, and measure its latency on consumer hardware.


**3. Mentor Preference**

**Note:** *List any mentor pairs you have already consulted and/or your top mentor choices.*

| **Preference** | **Mentor Names** | **Reason / Relevant Expertise** |
| :---: | :---: | :---: |
| 1 | Aditya | Area of interest matches our project’s requirements, past projects (personalised recommender systems) CV would be useful for us to learn from |
| 2 | Xinlei | Background in ML projects associated with healthcare, probably will  give us insights on what we have not thought to consider |
| 3 | Supa-att | Reinforcement learning and CV experience from past projects |



**4. Project Idea**

| **Project Title** | Echo: A Privacy-First Personalised Reminiscence Feed for People with Dementia |
| :---: | --- |

**4.1 Problem Statement & Motivation**

**Note:** *Explain the problem or opportunity, why it matters, and what motivated the team to pursue it. Frame the problem in a way that can be investigated or addressed using data.*

Singapore's population is aging quickly, and dementia affects roughly 1 in 10 people aged 60 and above (IMH Well-being of the Singapore Elderly study). There is no cure, so day-to-day care focuses on keeping the person engaged, calm and connected to the people around them. Families and caretakers often struggle to do this: conversation becomes harder as recent memory fades, and they have little visibility into what their loved one still responds to.

We chose reminiscence therapy (RT) as the basis for our project because it works with what dementia tends to leave intact. Memory for recent events declines early, but long-term autobiographical memories of childhood, work, family and festivals often remain accessible much longer. RT uses familiar photos, music and objects to prompt conversation about that past. It is low-risk, guidelines recommend it (NICE NG97: "consider group reminiscence therapy"), and a Cochrane review of 22 trials found small but real benefits for mood and communication in some formats, with no harm. Its main input, personal photos and media, is also something families already have and that ML can organise.

RT's benefits depend on personalised content and social engagement. Generic memory triggers on their own are not consistently beneficial, while content tied to the person's own life stages is linked to better mood. This is why RT usually needs a trained facilitator or a family member who knows the person's life story. Existing media apps do not fill the gap: they use generic content, optimise for watch time, and send sensitive family photos to the cloud.

We first built Echo at the iNTUition 2026 hackathon as a proof of concept that reminiscence therapy can be delivered through a simple swipeable feed of personal photos and videos. The prototype showed us that the format works, but there was no adapter engine behind it. Every user saw the same feed, and caretakers learned nothing from it. For DAP, we want to take Echo further by building software that does part of what a good RT facilitator does. A facilitator knows the person’s photos and life story, notices what they respond to, and adjusts what they show next. We will use **computer vision** to understand and tag each photo by scene, era and life stage, and **reinforcement learning** (a contextual bandit) to learn from each person’s reactions and adapt the feed over time. Caretakers will also get **engagement reports** with suggested conversation topics. Everything runs on the device, so no family photos or behavioural data leave the phone. We position Echo as a tool that supports engagement and conversation, not a replacement for human contact or a treatment for dementia.


**4.2 Project Description / Proposed Approach**

**Note:** *Describe what you intend to build or analyse, the expected workflow, and the main output or deliverable. Keep this at a high level; detailed implementation decisions can change later.*

We will rebuild Echo as a Flutter mobile app in which all models and data stay on the phone. Its three ML components mirror the parts of a facilitator’s job described in 4.1. The hackathon prototype’s interface design and interaction patterns carry over as the starting point.

**1. Understanding the content (computer vision):** one lightweight image encoder runs on the phone, with small heads that tag each photo or video by scene, objects, estimated era and life stage (e.g. childhood, work, wedding, festivals). Video is sampled at about 1 frame per second. Tags are computed once at upload and cached, replacing the prototype’s cloud vision model.

**2. Adapting to the person (reinforcement learning):** a contextual bandit learns from each person’s reactions which kinds of content they respond to, and chooses what to show next. Because it learns over photo features, not individual photos, a reaction to one photo carries over to similar ones. A caretaker-filled profile (background, hobbies, era, life history) sets its starting preferences. The reward counts likes, replays and caretaker-noted positive reactions rather than time spent, and treats quick exits and caretaker flags as negative.

**3. Updating the family (reports):** plain-language engagement summaries with suggested conversation topics, built from the interaction logs. Reports describe engagement only and never make a diagnosis.

**Design principles from the RT evidence:** Echo is designed to be used alone or alongside a family member as a conversation prompt, and it prioritises the person’s own photos over generic content. On-screen prompts are open (“Tell me about…”) rather than quiz-style, and sessions have time limits. The caretaker can remove any content, override any tag, and block sensitive topics such as wartime memories.

**Final deliverables:** a working Flutter app with all inference and learning on the device; an evaluation report comparing each model against its baselines; a size and speed benchmark on a mid-range phone; and results from real-user testing.


**4.3 Key Research Question(s)**

**Note:** *Write 1-3 questions that your project should be able to answer by the end of the programme.*

- Can a lightweight vision model, chosen by comparing candidate encoders on a mid-range phone, tag personal and Singapore-specific photos by scene, object, era and life stage accurately enough (target precision@5 ≥ 0.7) to drive personalisation?
- Can a contextual bandit (a simple form of reinforcement learning) learn each person’s preferences from their reactions? Specifically, does it beat random and popularity-based feeds on positive-response rate, recover simulated users’ hidden preferences, and adapt within a small number of sessions, in simulation, offline replay and real usage logs?
- When consenting users run Echo on their own phones, does the adaptive personalised feed draw more positive reactions and conversation than a generic era-content feed, and do caretakers find the reports accurate and useful? 


**4.4 Intended Users / Beneficiaries & Expected Value**

| **Stakeholder / User** | **How they may use or benefit from the project** |
| :---: | :---: |
| People with dementia | Familiar, personalised content in a calm interface with large touch targets; something to enjoy alone or to talk about with family, instead of generic media built for watch time. |
| Family / professional caretakers | Less effort curating content; insight into what the person responds to over time; full control over content and tags. |
| Day-care centres / eldercare organisations | A low-cost reminiscence tool that does not need staff present; privacy-safe because data stays on the device, which simplifies PDPA compliance. |

---

**10. Key Risks, Dependencies & Scope Considerations**

**Note:** *Identify anything that could materially affect delivery, such as API limits, data availability, compute requirements, external approvals, or an overly ambitious scope. Include a simple mitigation where possible.*

| **Risk / Dependency** | **Potential Impact** | **Mitigation / Fallback** |
| :---: | :---: | :---: |
| Testing with people who have dementia requires ethics approval and access to a care facility. | No real-user validation of the recommender or reports. | Test with caretakers and healthy older adults only; rely on simulated users for the recommender; treat a day-care pilot as a bonus. |
| Reminiscence can surface distressing or traumatic memories (e.g. the Japanese Occupation), and long dwell time may signal distress rather than enjoyment. | Feed recommends upsetting content; reward learns the wrong thing. | Reward excludes dwell time; caretaker topic blocklist and “less of this” flag; sensitive-topic tags in the labelled set; open, non-quiz prompts. |
| A solo, passive feed may not deliver benefit (evidence favours personalised, social use). | App gets engagement but little real value. | Design for co-viewing with conversation starters; prioritise personal content; RQ3 tests this directly; position as an engagement tool, not a treatment. |
| Models too large or slow to run locally. | Breaks the local-first promise. | Benchmark early (Winter Week 1); use MobileCLIP or quantised models; fall back to a laptop “home server” on the local network. |
| Scope creep (Flutter rewrite, voice cloning, local LLM). | Core ML work left unfinished. | Keep the existing app as the demo shell; Flutter and the LLM are stretch goals only after Milestone 3. |
| Public datasets do not reflect Singapore or personal photos. | Tagger performs poorly on real content. | Hand-labelled local test set and NLB/NAS images; caretaker can correct tags, and corrections are logged as a training signal. |
| Proxy datasets (KuaiRec) do not transfer to Echo’s interaction format. | Offline results look better than real use would. | Validate on the synthetic Echo-format simulator, not only on proxy datasets. |
