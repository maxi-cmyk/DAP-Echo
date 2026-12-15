# Research, Datasets & Initial EDA

> Source: [Team 30 DAP Project Proposal](https://docs.google.com/document/d/1pa0SmWUyksGX9nxXc63Oqnyg0jnxz2oABCV1V4ZMKj0/edit)

**6. Research Done**

**Note:** ***Share relevant links and give a short description of what each source is about and how it informs your project idea. Sources may include papers, articles, existing products, tutorials, API documentation, or similar projects.***

| **No.** | **Link / Source** | **What the research is about** | **How it informs your project** |
| :---: | :---: | :---: | :---: |
| 1 | Woods et al. (2018), Reminiscence therapy for dementia, Cochrane Review (22 RCTs, 1,972 people). [https://doi.org/10.1002/14651858.CD001120.pub3](https://doi.org/10.1002/14651858.CD001120.pub3) | Highest-certainty evidence on RT: small gains in communication (group RT) and mood (individual RT), a slight quality-of-life benefit in care homes, a very small cognitive effect, no harm. NICE NG97 recommends it cautiously. | Frames our problem and expectations: Echo targets engagement and mood, not cognition or disease progression, and reports never claim clinical effects. |
| 2 | Macleod et al., analysis of the content used in the Cochrane RT trials. [https://journals.sagepub.com/doi/10.1177/1471301220941275](https://journals.sagepub.com/doi/10.1177/1471301220941275) | Generic “memory triggers” alone were not consistently beneficial; “life stages” content was linked to better mood and quality of life. | Justifies prioritising personal photos, adding life-stage tags to the tagger, and treating generic era content as secondary. |
| 3 | Tran, Hu & Kuan (2026), meta-analysis of digital reminiscence therapy, BMC Neurology. [https://link.springer.com/article/10.1186/s12883-026-04759-y](https://link.springer.com/article/10.1186/s12883-026-04759-y) | Digital RT evidence is still inconclusive; personalised and socially engaging formats were most associated with good outcomes. | Supports designing for co-viewing and conversation, and is why RQ3 compares personalised and generic feeds instead of assuming a benefit. |
| 4 | Astell et al. (2018), CIRCA (Computer Interactive Reminiscence and Conversation Aid).[https://alz-journals.onlinelibrary.wiley.com/doi/10.1016/j.trci.2018.08.003](https://alz-journals.onlinelibrary.wiley.com/doi/10.1016/j.trci.2018.08.003) | Touchscreen reminiscence tool with generic photos, video and music; people with dementia started more conversations and were more equal partners than with traditional methods. | Closest existing product. Echo differs by personalising content automatically from interaction data and by reporting to caretakers. |
| 5 | Radford et al. (2021), Learning Transferable Visual Models From Natural Language Supervision (CLIP). [https://arxiv.org/abs/2103.00020](https://arxiv.org/abs/2103.00020) | Contrastive image–text pretraining that enables zero-shot image tagging. | Our tagging baseline and the embedding space the recommender uses for content similarity. |
| 6 | Li et al. (2010), A Contextual-Bandit Approach to Personalized News Article Recommendation. [https://arxiv.org/abs/1003.0146](https://arxiv.org/abs/1003.0146) | LinUCB, and offline replay evaluation of bandit algorithms on logged data. | Our recommendation approach, and how we evaluate it without live users. |
| 7 | Echo hackathon repository. [https://github.com/maxi-cmyk/echo](https://github.com/maxi-cmyk/echo) | Our own iNTUition 2026 prototype: swipe feed, caretaker mode, LLaVA descriptions, voice narration. | Validates the UX; shows which parts are still cloud-dependent and need replacing with local ML. |

**7. Datasets / Data Sources to be Used**

**Note:** *List the datasets, APIs, or data sources you expect to use. If a source is tentative, indicate that clearly. Consider whether the data is accessible, sufficiently complete, and appropriate for your intended use.*

| **No.** | **Dataset / API / Source** | **Link / Access Method** | **Key Information Available** | **Planned Usage in Project** |
| :---: | :---: | :---: | :---: | :---: |
| 1 | Open Images V7 | [https://storage.googleapis.com/openimages/web/index.html](https://storage.googleapis.com/openimages/web/index.html)  (subset via FiftyOne) | \~9M images with image-level labels and bounding boxes across thousands of classes. | Fine-tuning and evaluating object and concept tags. |
| 2 | Places365 | [http://places2.csail.mit.edu](http://places2.csail.mit.edu) | \~10M scene images across 365 scene classes; pretrained models available. | Scene and setting classification (e.g. kitchen, beach, market, void deck). |
| 3 | Date Estimation in the Wild (Müller et al., 2017) (tentative) | Public research dataset (download from the authors’ project page) | \~1M Flickr photos labelled by year taken, 1930–1999. | Training the era-estimation head, so content can be matched to the user’s formative years. |
| 4 | KuaiRec + MovieLens 25M / Tag Genome | https://arxiv.org/abs/2202.10842 ; [https://grouplens.org/datasets/movielens/](https://grouplens.org/datasets/movielens/) | KuaiRec: dense implicit feedback (watch ratio) from a short-video app. MovieLens: 25M ratings plus item–tag relevance scores. | Developing and evaluating the recommender offline. KuaiRec is the closest match to Echo’s swipe-feed signals; MovieLens is used for content-based (tag) experiments. |
| 5 | Synthetic Echo interactions + team-labelled photo set | Generated by our simulator / collected and labelled by the team | Simulated users with known preferences in Echo’s exact log format; 200–300 Singapore and family-style photos labelled by the team. | Testing the recommender on Echo’s real data format; testing the tagger on local content that public datasets under-represent. Era-appropriate Singapore content may come from NAS PictureSG, subject to licensing. |
| 6 | NLB / National Archives Reminiscence Library Package (+ NAS PictureSG) | Free downloads from NLB; full versions on the AIC Activity Repository | Facilitation guides and slides on Singapore themes such as Kampong Days, National Campaigns, and Customs and Traditions. | Era-appropriate Singapore content for the generic feed (cold start and RQ3 comparison), and extra test images for the tagger. Reuse terms to be confirmed. |

**8. Initial EDA / Preliminary Exploration**

**Note:** *If you have already explored the data, share a notebook, repository, screenshots, or brief findings.*

| **Notebook / Repository / Link** | **Key observations, feasibility checks, or early findings** |
| :---: | :---: |
| [https://github.com/maxi-cmyk/echo](https://github.com/maxi-cmyk/echo) | **Hackathon proof of concept:** working swipe feed, PIN-locked caretaker mode, media upload with automatic LLaVA descriptions, like/recall interactions, sundowning mode and voice commands. **Findings:** (1) LLaVA (\~4.7 GB) is too heavy for tablets and currently needs an ngrok tunnel, so smaller dedicated vision models are needed. (2) The like/recall interactions already produce the implicit signals a recommender needs. (3) Supabase cloud storage would need to be replaced to meet the local-first goal. **Planned before kickoff:** zero-shot CLIP test on \~50 sample photos to report a first precision figure. |
| [https://colab.research.google.com/drive/1YMFS\_L1jhJ09\_zsO7sRGvWYmkc-FcQ-R?usp=sharing](https://colab.research.google.com/drive/1YMFS_L1jhJ09_zsO7sRGvWYmkc-FcQ-R?usp=sharing) | **DAP Initial EDA Template** |
