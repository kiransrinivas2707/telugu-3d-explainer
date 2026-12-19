# Instagram check + IG-native reverse engineering (18 Dec 2026)

How this was read: in-app desktop browser = logged into the owner's Instagram
(`kiransrinivas2707`, Kiran Srinivas — 3 posts, 781 followers, 854 following, personal photos
2023–2025, no reels). With that session the Reels tabs of `@gtexplains` and `@mambastudios052`
were fully readable (grid, view counts, captions). View counts are IG's rounded public counters.

---

## 0. Owner's Instagram — what is there

- Logged-in account: **@kiransrinivas2707** — personal, 3 photo posts, no Reels, no niche.
- No existing 3D / content page under this login. Clean slate; nothing to conflict with.

---

## 1. @gtexplains — 93 posts, 190K followers, ~2 posts/day

### Top reels (views)

| Reel topic (first line of caption) | Views |
|---|---:|
| Samudram meedha bridges ela kadathaaru? (how sea bridges are built) | **10M** |
| Oka dam ela kadathaaru telusaa? (how a dam is built) | **4.9M** |
| Hyderabad nunchi America ki mee "Hello" ela velthundho? (undersea cable/internet) | **3.9M** |
| Mee boat ni submarine ga ela maarchaali telusaa? | **3.6M** |
| Kadhuluthunna train lo tap ki neellu ela vasthaayi? | **3.3M** |
| Cricket stadium ni ela kadathaaru telusaa? | **2.9M** |
| Lakshmanudi nidhra evaru theesukunnaru telusa? (mythology) | **2.9M** |
| Nuclear bunker ela kadathaaro telusaa? | **2.4M** |
| Sabarimala Swamy yatra lo prathi step elaa untundho telusaa? | **2.2M** |
| Station lo track ki dead end endhuku pedathaaru telusa? (buffer stop) | **1.9M** |
| HDFC ATM ki mee SBI balance ela thelusthundho telusaa? | **1.9M** |
| Godavari road-cum-rail bridge ni ela kattaaru telusaa? | **1.8M** |
| Munigipoye 1400 ella gudini ela kaapaadaaru? (Alampur temple relocation) | **1.7M** |
| Adavilo vedhuru illu ela kadathaaru telusaa? (bamboo hut) | **1.5M** |
| Godavari meedha Polavaram dam ela kadathaaru telusaa? | **1.5M** |
| Vadlu biyyam gaa ela maaruthaayo telusaa? (rice mill) | **1.1M** |
| Borewell ela vesthaaro meeku telusaa? | **1.1M** |
| Paara nunchi JCB ela thayaaravuthundho telusaa? | **1.0M** |
| India daggara unna top 5 missiles ento telusa? | 910K |
| Gold ekkadi nunchi vasthundho telusaa? | 865K |
| Donate chesina blood patient ki ela cheruthundho telusaa? | 630K |
| 8 agencies, 8 rakala crimes — ye case ye agency ki? | 615K |
| Bill kattakunda bayataki vellithe gate ki ela telusthundhi? (EAS tag) | 566K |

### Recent uploads (newest shortcodes; views)

Vizag lo 2 ships ni enduku munchesaaru 62.9K · Srisailam dam ni battery laa 39.5K · Chekka board
tho drone 48.6K · Khaalii ground ni airport ga 85.4K · Sabarimala dharshanam step by step 596K ·
Ellora Kailasa temple 54.1K · Great Pyramid 138K · Alampur temple relocation 1.7M · Vizag dry dock
350K · Durgam Cheruvu cable bridge 328K · Kaleshwaram lift 304K · Rice mill 1.1M · Sea salt 333K ·
Borewell 1.1M · JCB 1M · Cricket stadium 2.9M · Bamboo hut 1.5M · Submarine 3.6M · Polavaram 1.5M ·
Door lock 56.5K · Godavari bridge 1.8M · Atomic bunker 2.4M · India geography 72.1K · Dam 4.9M ·
Highway 741K · Tirumala 10 numbers 474K · India→America walk 725K · AC drain water 82.9K · Ayyappa
ornaments 184K · Metro ballast 85.3K · Police ranks 138K · Vishnu avatars 106K · Dinosaurs 87.2K ·
Tubeless tyre 262K · ATM cash 35.9K · 11 emergency numbers 108K · Zoo 54.9K · Solar panel 37.5K ·
Dolo 650 80.4K · House construction 175K · RTC bus diesel 664K · Train phone charging 382K ·
Tirumala darshan types 650K · Sarpanch→PM power 149K · Ration rice 128K · Shani dev 417K ·
Train tap water 3.3M · Sarpanch election 91.4K · Chicken biryani 441K · GST 63.5K · Courts 305K.

### Caption / title template (every post)

`[Second-person Telugu question] … telusaa? / ela …?` → `Choodandi!` → 2–5 line plain-Telugu
explanation with numbers → `Meeru eppudaina X choosaaraa? Comments lo cheppandi 👇` → 15–25 keywords
(incl. `3d animation, telugu facts, telugu reels`) → hashtags. Many start with `🔗 Link in bio – to
create videos like this` or `comment "CREATE"` (the AI Creator Masterclass funnel).

### What wins vs loses on GT's IG

- **Wins:** mega-structure builds; systems behind things you touch (train water, ATM/UPI, rice mill,
  borewell, biryani chicken, RTC diesel); temple/devotional systems (Lakshmana, Sabarimala, Alampur,
  Tirumala, Shani); local landmarks (Durgam Cheruvu, Kaleshwaram, Godavari bridge, Vizag dry dock).
- **Loses:** generic GK lists (geography 72K, zoo 55K, GST 63K, emergency numbers 108K, police ranks
  138K) and "small mechanism you think you already know" (door lock 56K, solar panel 37K,
  ATM machine 36K, AC water 83K, metro ballast 85K).

---

## 2. @mambastudios052 — 33 posts, 25.9K followers

| Caption hook | Views |
|---|---:|
| 17,500 cranes vs ONE Hanuman (Sanjeevani mountain weight) | **3.8M** |
| When Ghatotkacha died, the Pandavas wept… but Krishna danced. | **3.4M** |
| Ravana's biggest enemy wasn't Rama… she was inside his own palace (Surpanakha) | **2.7M** |
| Everyone knows Jatayu… But without his elder brother Sampathi, Hanuman would never have found her! | **2.3M** |
| Ravana… was trapped in Vali's armpit and carried across the four oceans! | **2.1M** |
| "Parashurama spared Ravana because he was a Brahmin." That's a myth. | **1.4M** |
| Mahadev edit (short) | 1.0M |
| Lord Rama shot arrows at his own greatest devotee, Hanuman… and still couldn't win? | 806K |
| Part 2: Why did Sri Rama shoot Vali from behind a tree? | 718K |
| Ravana asura or rakshasa? | 566K |
| Did Lakshmana really stay awake for 14 years? | 412K |
| Hanuman was married 😳 | 390K |
| Kumbhakarna: 1,000 drums, conches and elephants just to wake him up | 366K |
| He challenged Sri Rama… sat in the same court as Sri Krishna… guru of Kalki — is Parashurama still alive? | 360K |
| The Ramayana almost stopped here! (one man's words turned Ravana back) | 283K |
| Arjuna lost a war… to his own son (Babruvahana) | 252K |
| He captured Indra… died by Indra's own weapon (Indrajit) | 244K |
| Sleep 6 months like Kumbhakarna | 218K |
| Original Ramayana darker than you think | 153K |
| Asuras were Indra's elder brothers. So why did they always attack him? | 149K |
| Karna's one decision | 137K |
| Why does Vishnu keep taking birth — five curses | 104K |
| Hanuman had a son? | 62.4K |
| Hanuman could have killed Ravana that day | 53.7K |
| Who really defeated Bhasmasura | 47.6K |
| Parashurama–Bhishma 23-day war | 45.1K |
| How tall was Kumbhakarna | 43.7K |
| Shukracharya drank his own disciple | 27.5K |
| Draupadi's hair revenge | 24.3K |
| Rama had an elder sister Shanta | 19.8K |
| Ravana's brother (Vibhishana) at Rama's camp | 15.7K |
| Sage kicked Vishnu on the chest | 9.4K |
| Hanuman grew 80× taller than Everest… next moment thumb-sized (Surasa) | 4.7K |

**Template:** English one-line shock + 2–3 numbered curiosity questions + `Tell us in the comments 👇`
+ `Source: <parva>` + `Follow for Part 2`. Video is Telugu narration; bio link → the matching YouTube
long-form (`youtu.be/NFvhOY6n1hg`).

**Wins:** power comparison (cranes vs Hanuman), relationship surprise ("X was married / had a son /
had an elder sister"), death-with-hidden-reason (Ghatotkacha, Kumbhakarna), myth-busting ("that's a
myth"), Part-2 series. **Loses:** straight trivia questions (how tall, what did he say) and captions
with no "everyone knows X… but Y" contradiction.

---

## 3. What this means for a new 3D account

- IG rewards volume: GT = 93 posts / ~2 a day and every post is also a funnel ad for its course;
  Mamba = 33 posts with 6–8 outliers above 1M.
- The IG-native title is **not** the YouTube title: it is a spoken-in-video Telugu second-person
  question ("Mee bike lo petrol ekkada nunchi vasthundho telusaa? Choodandi!") plus a comment question.
- Proven high-ceiling lanes on IG right now: (1) 3D how-it's-built / hidden-system explainers
  (GT: 10M, 4.9M, 3.9M, 3.6M, 3.3M, 2.9M…), (2) devotional/mythology shock stories (Mamba: 3.8M,
  3.4M, 2.7M, 2.3M, 2.1M…; GT's own devotional exceptions 2.9M, 2.2M, 1.7M).
- A new 3D account can win by avoiding GT's losing buckets (generic GK lists, tiny known mechanisms)
  and focusing on: mega-structure builds + regional landmark systems (dams, ports, bridges,
  temple relocation) + devotional heritage engineering + food/transport supply stories — or by
  entering the 3D temple/ancient-engineering mystery niche where the 3D kit and devotional
  curiosity overlap.
