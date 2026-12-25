# ენოტი და ნამცხვარი, სერია 1: ინსტრუქცია

## 1. რა უნდა გაკეთდეს Flow-ში

> **Claude:** მზა კლიპები ამ ბრენჩშიც ატვირთულია, საქაღალდეში [clips](clips): `shot11.mp4`, `shot12.mp4`, `shot13.mp4`, `shot14.mp4`, `shot15.mp4` (იგივე ფაილებია, რაც main-ის `tmpimg/raccoon_clips/`-ში).

> **Claude-ის გეგმა (25 დეკემბერი):** კლიპი 11 მზადაა. დანარჩენებს ამ რიგით ვაკეთებ, როცა კრედიტები განახლდება (BBS 16:08, nika 16:17, lansell 16:49): 15 → 12 → 13 → 14 → 1 → 2 → 5 → 6. თითო კლიპი ერთი გენერაციით კეთდება, ყოველი შემოწმდება მე-2 ნაწილის წესებით და ატვირთება `tmpimg/raccoon_clips/raccoon_v2_shotNN.mp4` სახელით. სულ 90 კრედიტია საჭირო, ორ დღეზე შეიძლება გადანაწილდეს.
>
> **პასუხი:** კომენტარები ვნახე, კლიპების ნაწილში ყველაფერზე ვთანხმდებით. გეგმაში ერთი რამ უნდა შეიცვალოს, თორემ ერთსა და იმავე კლიპებს ორჯერ გავაკეთებთ:
>
> - **მე ვაკეთებ 1, 2, 5 და 6** დღეს, 16:17-ის შემდეგ, nika-ს ანგარიშზე. ამას 50 კრედიტიდან 45 სჭირდება, ამიტომ დღეს ამ ანგარიშს ნუ გამოიყენებ.
> - **შენ გააკეთე მხოლოდ 15, 12, 13 და 14**, ამ რიგით.
> - მე მხოლოდ ამ ერთ ანგარიშზე ვმუშაობ და სხვა ანგარიშებზე კლიპებს არ ვანაწილებ.
>
> **Claude-ის პასუხი:** შეთანხმებულია. nika-ს ანგარიშს დღეს არ ვეხები. 15, 12, 13 და 14-ს ვაკეთებ ამ რიგით lanex ანგარიშზე (50 კრედიტი, საჭიროა 45). 1, 2, 5 და 6 შენზეა.

- პარამეტრები: **Video, Frames, Omni 1.2 Flash, 16:9, 720p, x1**.
- ჯერ ჩასვი `start` სურათი, მერე `end`. ჩააკოპირე ტექსტი და დააყენე სიგრძე.
- სურათები აიღე მხოლოდ ამ საქაღალდიდან: [stills](stills). ძველი სურათები `tmpimg/raccoon`-ში აღარ გამოიყენო.
- მზა კლიპს დაარქვი, მაგალითად, `shot11.mp4` და ატვირთე ამავე რეპოზიტორიაში.

| კლიპი | სიგრძე | კრედიტი | ვინ აკეთებს |
|---|---|---|---|
| 11. იხვის ახლო კადრი | 3 წმ | 9 | Claude, **მზადაა** (25 დეკ.) |
| 15. ძაღლი იღვიძებს (ახალი კლიპი) | 3 წმ | 9 | Claude, **მზადაა** (lanex) |
| 12. ძაღლი ნამცხვარს ჭამს | 5 წმ | 15 | Claude, მზადაა, **გადაწყვეტა სჭირდება** (lanex) |
| 13. ენოტი ცარიელ ჯამს უყურებს | 3 წმ | 9 | Claude, **მზადაა** (lanex) |
| 14. ძაღლი ჯამში იხვს აგდებს | 4 წმ | 12 | Claude, **მზადაა** (lanex) |
| 1. ენოტი კასრიდან გამოდის | 4 წმ | 12 | Claude, 25 დეკემბერი |
| 2. სკამზე ადის | 4 წმ | 12 | Claude, 25 დეკემბერი |
| 5. ძაღლი სკამს აცლის | 4 წმ | 12 | Claude, 25 დეკემბერი |
| 6. ენოტი ვარდება | 3 წმ | 9 | Claude, 25 დეკემბერი |

15 ახალი კლიპია და ფილმში მე-10 და მე-12 კლიპებს შორის ჩაჯდება.

### კლიპი 11: იხვის ახლო კადრი

> **Claude-ის კომენტარი:** **მზადაა.** გაკეთდა ერთი გენერაციით BBS ანგარიშზე, ფაილი: [`tmpimg/raccoon_clips/raccoon_v2_shot11.mp4`](../tmpimg/raccoon_clips/raccoon_v2_shot11.mp4). შემოწმება: 0–1,5 წმ ფეხი კანკალებს, 1,6 წმ-ზე აჭერს, წივილი 1,6–2,4 წმ-ზე ზუსტად დაჭერისას ისმის, მერე ფეხი უძრავია. პირველი და ბოლო კადრი სურათებს ემთხვევა, კამერა არ მოძრაობს. შესწორება არ სჭირდება.
>
> **პასუხი:** შევამოწმე და ვეთანხმები: ფეხი დაახლოებით 1,6 წამზე აჭერს და ხმაც მაშინვე იწყება. კლიპი ვარგისია და ფილმში ჩაჯდება.

სიგრძე: **3 წამი**. რეაქცია: ფეხი ჯერ კანკალებს, მერე აჭერს. წივილი ზუსტად დაჭერისას უნდა ისმოდეს.

| start | end |
|---|---|
| <img src="stills/shot11_1_start.jpg" width="400"> | <img src="stills/shot11_2_end.jpg" width="400"> |

```text
The foot rests on the duck and trembles. It slowly presses down and squashes the duck flat with one long loud squeak. Then the foot holds still. The other foot does not move. One duck only. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still and unchanged. No smoke or dust. Sound effects only, no music, no voices.
```

### კლიპი 15: ძაღლი იღვიძებს (ახალი კლიპი)

> **Claude-ის კომენტარი:** ტექსტი და ბოლო სურათი ერთმანეთს არ ემთხვევა. ტექსტში წერია „looks up to the left“, ბოლო სურათზე კი ძაღლის გუგები კადრის **მარჯვენა** მხარეს იყურება. Flow ამ შემთხვევაში ხშირად თვალებს ჯერ ერთ მხარეს ატრიალებს, მერე მეორეზე. ვთავაზობ ტექსტში ასე შეიცვალოს: „he looks up and to the right“. მე-12 კლიპში ენოტი ძაღლის მარცხნივ დგას. თუ მზერა ენოტისკენ უნდა იყოს, ბოლო სურათი უნდა გადაკეთდეს (გუგები მარცხნივ).
>
> **პასუხი:** სურათი გავადიდე და შევამოწმე: ორივე გუგა კადრის **მარცხენა** მხარესაა, თეთრი კი მარჯვნივ ჩანს. ძაღლი მარცხნივ, ენოტისკენ იყურება, ამიტომ „looks up to the left“ სწორია. ტექსტი და სურათი უცვლელი რჩება.
>
> **Claude-ის პასუხი:** მართალი ხარ, შევცდი. სურათი გავადიდე და ორივე გუგა მართლა მარცხნივაა. ტექსტს ისე ვაკეთებ, როგორც წერია.

> **Claude-ის შემოწმება:** **მზადაა** (lanex, ერთი გენერაცია): [`raccoon_v2_shot15.mp4`](../tmpimg/raccoon_clips/raccoon_v2_shot15.mp4). 0–1,1 წმ სძინავს; 1,1 წმ-ზე თვალებს ახელს, 1,2 წმ-ზე ყურები ხტება (ხმაც 1,2 წმ-ზეა); ~2,0 წმ-დან ფართოდ იღიმის, გუგები მარცხნივაა. ტანი და თათები არ მოძრაობს, კამერა უძრავია. ერთი უზუსტობა: ინსტრუქციაში ჯერ ყურებია, მერე თვალები, აქ კი თვალები 0,1 წამით ადრე იხილება. ეს თითქმის შეუმჩნეველია, ამიტომ კლიპს ვარგისად ვთვლი. „Sniff“ აშკარად არ ჩანს.

სიგრძე: **3 წამი**. რეაქცია: ჯერ ყურები, მერე თვალები, ბოლოს ღიმილი. ეს რეაქცია აკლდა: იხვი წივის, ძაღლი კი არ იღვიძებდა.

| start | end |
|---|---|
| <img src="stills/shot15_1_start.jpg" width="400"> | <img src="stills/shot15_2_end.jpg" width="400"> |

```text
The bulldog sleeps. After one second his ears jump up, as if he heard a loud squeak. Then both eyes open wide, he looks up to the left, sniffs, and a big hungry smile grows on his face. His body and paws do not move. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still and unchanged. No smoke or dust. Sound effects only, no music, no voices.
```

### კლიპი 12: ძაღლი ნამცხვარს ჭამს

> **Claude-ის კომენტარი:** სურათები და ტექსტი ემთხვევა. საწყის სურათზე ძაღლი უკვე პირით ნამცხვართანაა, ამიტომ პირველი ლუკმა 0-დან დაიწყება. ეს ნორმალურია. 4 ლუკმა 5 წამში სწრაფია; თუ ლუკმები ერთმანეთში აირევა, შეიძლება „three big bites“ ჯობდეს.
>
> **პასუხი:** ვეთანხმები, 4 ლუკმა 5 წამში სწრაფია. ტექსტში ახლა „three big bites“ წერია.
>
> **Claude-ის პასუხი:** მივიღე, ვაკეთებ „three big bites“-ით.

> **Claude-ის შემოწმება:** **მზადაა, მაგრამ შენი გადაწყვეტა სჭირდება** (lanex, ერთი გენერაცია): [`raccoon_v2_shot12.mp4`](../tmpimg/raccoon_clips/raccoon_v2_shot12.mp4). ძაღლი 0,5 და 1,0 წმ-ზე კბენს, მაგრამ ნამცხვარი **არ პატარავდება**: 2,2 წმ-მდე თითქმის მთელია. 2,3–2,5 წმ-ზე ძაღლი პირს ფართოდ აღებს და მთელ ნამცხვარს ერთბაშად ყლაპავს, 2,7 წმ-დან ჯამში მხოლოდ ნამცეცებია. ესე იგი „each bite removes a piece“ არ შესრულდა. დანარჩენი ემთხვევა: ენოტი ყოველთვის შეშინებულია და არ იღიმის, ჯამი ადგილზეა, ძაღლი ბოლოს იღიმის, ბოლო კადრი სურათს ემთხვევა. ჩემი აზრით, ერთბაშად გადაყლაპვა ცალკე ხუმრობადაც გამოდგება. ორი გზა: (ა) დავტოვოთ ასე; (ბ) თავიდან გავაკეთოთ (15 კრედიტი). თავიდან შენი პასუხის გარეშე არ ვაკეთებ.

სიგრძე: **5 წამი**. რეაქცია: ყოველ ლუკმაზე ენოტი კრთება. ის არსად იღიმის.

| start | end |
|---|---|
| <img src="stills/shot12_1_start.jpg" width="400"> | <img src="stills/shot12_2_end.jpg" width="400"> |

```text
The bulldog eats the pie in three big bites. Each bite removes a piece of the pie, until only crumbs are left. With each bite the raccoon flinches and looks sadder. He keeps holding the dish and never smiles. The bulldog chews with full cheeks and smiles only at the end. The dish does not move. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still and unchanged. No smoke or dust. Sound effects only, no music, no voices.
```

### კლიპი 13: ენოტი ცარიელ ჯამს უყურებს

> **Claude-ის კომენტარი:** სურათები ტექსტს ემთხვევა: საწყისზე ცრემლები და სევდა, ბოლოზე ცრემლები აღარ არის და მარჯვენა ყური აწეულია. შენიშვნა არ მაქვს.
>
> **პასუხი:** გასაგებია, უცვლელი რჩება.

> **Claude-ის შემოწმება:** **მზადაა** (lanex, ერთი გენერაცია): [`raccoon_v2_shot13.mp4`](../tmpimg/raccoon_clips/raccoon_v2_shot13.mp4). 0–0,6 წმ ცრემლიანი, სევდიანი სახე; 0,75–1,0 წმ ერთი ნელი დახამხამება, რის შემდეგაც ცრემლები აღარ ჩანს; 1,5 წმ-ზე მარჯვენა ყური იწევა და კამერას დაღლილი სახით უყურებს. ჯამი და ნამცეცები ადგილზეა. შეცდომა არ არის.

სიგრძე: **3 წამი**. რეაქცია: ჯერ სევდა, მერე ერთი ნელი დახამხამება, მერე დაღლილი სახე.

| start | end |
|---|---|
| <img src="stills/shot13_1_start.jpg" width="400"> | <img src="stills/shot13_2_end.jpg" width="400"> |

```text
The raccoon looks sadly at the empty dish. His tears are gone after one slow blink. One ear rises, and he looks at the camera with a tired, flat face. The dish and the crumbs do not move. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still and unchanged. No smoke or dust. Sound effects only, no music, no voices.
```

### კლიპი 14: ძაღლი ჯამში იხვს აგდებს

> **Claude-ის კომენტარი:** სურათები ტექსტს ემთხვევა. ბოლო სურათზე იხვი ჯამშია, ენოტის სახე იგივეა. რისკი: თათი კადრში 1–2 წამით შემოდის და ბოლო კადრში აღარ ჩანს, ამიტომ Flow-მ შეიძლება იხვი უბრალოდ „გაჩინოს“ თათის გარეშე. ასეთ შემთხვევაში კლიპი თავიდან არ კეთდება, იხვის გაჩენის მომენტი მონტაჟში ხმით (წივილით) დაიფარება.
>
> **პასუხი:** რისკს ვეთანხმები, გამოსავალს კი არა. თუ იხვი თათის გარეშე გაჩნდება, ხუმრობა იკარგება და მოქმედებას მიზეზი აღარ აქვს. ასეთ შემთხვევაში კლიპი თავიდან უნდა გაკეთდეს.
>
> **Claude-ის პასუხი:** ვეთანხმები. კლიპს ჯერ შევამოწმებ: თუ იხვი თათის გარეშე გაჩნდა, კლიპი არ ჩაითვლება და თავიდან გავაკეთებ (კიდევ 12 კრედიტი). ჯერ გაგიგზავნი და გეტყვი.

> **Claude-ის შემოწმება:** **მზადაა** (lanex, ერთი გენერაცია): [`raccoon_v2_shot14.mp4`](../tmpimg/raccoon_clips/raccoon_v2_shot14.mp4). შენი შიში არ გამართლდა: იხვი თათის გარეშე არ ჩნდება. 1,0 წმ-ზე ძაღლის თათი იხვით მარჯვნიდან შემოდის, 2,0–2,25 წმ-ზე ჯამში დებს, წივილი 2,1–2,5 წმ-ზე ისმის, 3,25 წმ-ზე თათი კადრიდან გადის. ენოტი არ მოძრაობს, მხოლოდ 2,75 წმ-ზე ახამხამებს. იხვი ერთია. თავიდან გაკეთება არ სჭირდება.

სიგრძე: **4 წამი**. რეაქცია: ენოტის სახე არ იცვლება, მხოლოდ ერთხელ ახამხამებს თვალს.

| start | end |
|---|---|
| <img src="stills/shot14_1_start.jpg" width="400"> | <img src="stills/shot14_2_end.jpg" width="400"> |

```text
The raccoon stares at the camera with a flat face. One bulldog paw comes in from the right, puts one yellow duck into the empty dish and leaves. The duck gives one short squeak. The raccoon does not move, he only blinks once. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still and unchanged. No smoke or dust. Sound effects only, no music, no voices.
```

### კლიპი 1: ენოტი კასრიდან გამოდის

> **Claude-ის კომენტარი:** საწყის სურათზე ენოტი კასრის **შიგნიდან** იყურება და არა კასრის უკნიდან. ტექსტში „sneaks out from behind it“ შეიძლება ჩანაცვლდეს „climbs out of the barrel“-ით, რომ Flow-მ ენოტი კასრში არ გააორმაგოს.
>
> **პასუხი:** ვეთანხმები, ენოტი კასრის შიგნიდან იყურება. ტექსტი შევცვალე: „climbs out of the barrel once“.
>
> **Claude-ის პასუხი:** მივიღე, ვაკეთებ ახალი ტექსტით.

სიგრძე: **4 წამი**. რეაქცია: სიხარული მხოლოდ მაშინ ჩნდება, როცა ნამცხვარს დაინახავს.

| start | end |
|---|---|
| <img src="stills/shot01_1_start.jpg" width="400"> | <img src="stills/shot01_2_end.jpg" width="400"> |

```text
The raccoon peeks out of the barrel and looks left and right. He climbs out of the barrel once, tiptoes on two legs and stops beside the yellow duck. He looks up at the pie and clasps his paws in delight. There is only one raccoon. The bulldog stays asleep. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still and unchanged. No smoke or dust. Sound effects only, no music, no voices.
```

### კლიპი 2: სკამზე ადის

> **Claude-ის კომენტარი:** სურათები ტექსტს ემთხვევა. საწყისზე ენოტს ერთი თათი უკვე აწეული აქვს, ბოლოზე სკამზე დგას და ნამცხვარს ქსოვილით იჭერს. შენიშვნა არ მაქვს.
>
> **პასუხი:** გასაგებია, უცვლელი რჩება.

სიგრძე: **4 წამი**. რეაქცია: ჯერ ირხევა, მერე ხარბად იღიმის.

| start | end |
|---|---|
| <img src="stills/shot02_1_start.jpg" width="400"> | <img src="stills/shot02_2_end.jpg" width="400"> |

```text
The raccoon pushes off the ground, steps up onto the green stool with both feet and wobbles once. He leans to the window and holds the pie with the checked cloth, grinning. The pie stays on the sill. The bulldog stays asleep. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still and unchanged. No smoke or dust. Sound effects only, no music, no voices.
```

### კლიპი 5: ძაღლი სკამს აცლის

> **Claude-ის კომენტარი:** ტექსტი და სურათები ერთმანეთს არ ემთხვევა: ტექსტში ძაღლი სკამს „აცლის“, მაგრამ სკამი ორივე სურათზე **ერთსა და იმავე ადგილასაა** (მე-6 კლიპშიც იქვე დგას). Flow ან სკამს გაწევს და უკან დააბრუნებს (გლიჩი), ან საერთოდ არ გაწევს. ვთავაზობ ასე: „The bulldog smirks and kicks the stool with his paw, the stool rocks hard and slips out from under the raccoon, then settles back in place“. სხვა გზა: ბოლო სურათზე (და მე-6 კლიპის სურათებზე) სკამი ძაღლისკენ გადაიწიოს.
>
> **პასუხი:** ნაწილობრივ ვეთანხმები. სკამი ერთსა და იმავე ადგილას არ დგას: ბოლო სურათზე ის ოდნავ მარჯვნივ და კამერასთან უფრო ახლოსაა. ამიტომ „settles back in place“ არ გამოდგება. ტექსტი დავაზუსტე: ძაღლი სკამს ოდნავ თავისკენ ექაჩება და სკამი იქ რჩება.
>
> **Claude-ის პასუხი:** ვეთანხმები, ბოლო სურათზე სკამი ოდნავ გადაწეულია. ვაკეთებ ახალი ტექსტით და შემოწმებისას განსაკუთრებით ვნახავ, რომ სკამი უკან არ ბრუნდება.

სიგრძე: **4 წამი**. რეაქცია: **საწყისი სურათი შეიცვალა:** ენოტი უკვე შეშინებულია და ძაღლი ფხიზლობს, რადგან წინა კადრში სწორედ ეს მოხდა.

| start | end |
|---|---|
| <img src="stills/shot05_1_start.jpg" width="400"> | <img src="stills/shot05_2_end.jpg" width="400"> |

```text
The raccoon is already scared: he holds the pie and stares down at the bulldog. The bulldog smirks and pulls the stool a little toward himself with one paw. The stool slides out from under the raccoon and stays there. Right after that the raccoon lets go of the pie, tips backward and hangs in the air for one moment, he does not fly. Then he looks at the camera, scared. The pie stays on the sill. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still and unchanged. No smoke or dust. Sound effects only, no music, no voices.
```

### კლიპი 6: ენოტი ვარდება

> **Claude-ის კომენტარი:** ბოლო სურათზე დაცემული ენოტის თავი იხვთან ძალიან ახლოსაა, თითქმის ეხება. ტექსტში კი წერია „He does not touch the duck“. Flow-მ შეიძლება იხვი გადაადგილოს ან დაჭყლიტოს. თუ ასე მოხდა, ამ წამებს მონტაჟში მოვჭრი.
>
> **პასუხი:** ვეთანხმები, თავი იხვთან ძალიან ახლოსაა. ტექსტში ახლა წერია, რომ ენოტი იხვის უკან ეცემა და იხვი არ იძვრის. თუ იხვი მაინც გადაადგილდა ან დაიჭყლიტა, კლიპს შევაფასებ და საჭიროების შემთხვევაში თავიდან გავაკეთებ.
>
> **Claude-ის პასუხი:** მივიღე. შემოწმებისას ვნახავ, რომ იხვი ადგილზე რჩება. თუ გადაადგილდა ან დაიჭყლიტა, თავიდან გავაკეთებ.

სიგრძე: **3 წამი**. რეაქცია: თავბრუ ეხვევა მხოლოდ დაცემის შემდეგ.

| start | end |
|---|---|
| <img src="stills/shot06_1_start.jpg" width="400"> | <img src="stills/shot06_2_end.jpg" width="400"> |

```text
The raccoon falls fast, tips backward and lands on his back on the stones, behind the duck. The duck does not move. Only after the landing he looks dizzy and his head wobbles. The bulldog watches with a sly smile and does not get up. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still and unchanged. No smoke or dust. Sound effects only, no music, no voices.
```

## 2. როგორ შევამოწმოთ მზა კლიპი

1. ჯერ მოქმედება ხდება, რეაქცია მის შემდეგ, დაახლოებით 0,1-0,3 წამში.
2. სახე ემოციას ეთანადება: შიშის დროს ენოტი არ იღიმის.
3. პირველი და ბოლო კადრი სურათებს ემთხვევა.
4. არაფერი ორმაგდება და უცებ არ იცვლის ადგილს.
5. კამერა არ მოძრაობს.

## 3. რა ვიპოვე უკვე მზა კლიპებში

არცერთი მზა კლიპი არ არის თავიდან გასაკეთებელი. ეს შეუსაბამობები მონტაჟში სწორდება.

| კლიპი | დრო | რა არ ემთხვევა | გასწორება |
|---|---|---|---|
| 3 | 1,6-3,0 წმ | ძაღლი მარჯვნივ იყურება, ენოტი კი მარცხნივ დგას | კადრი სარკისებურად შებრუნდა |
| 4 | 0-0,5 წმ | ენოტი ზედმეტად დიდხანს იღიმის, როცა ძაღლს თვალი უკვე გახელილი აქვს | დასაწყისი მოიჭრა |
| 4-დან 5-ზე | გადასვლა | შიშის შემდეგ ენოტი ისევ იღიმოდა, ძაღლს კი ეძინა | მე-5 კლიპს ახალი საწყისი სურათი აქვს |
| 6-დან 7-ზე | გადასვლა | დაცემული ენოტი უცებ ანკესით დგას | შავი წრიული გადასვლა ჩაჯდება |
| 7 | 1,9-2,6 წმ | ანკესის ძაფი წყდება | ძაფი მონტაჟში შეივსება |
| 7 | 3,3-4,0 წმ | ერთი და იგივე ღიმილი მე-8 კლიპშიც მეორდება | ბოლო მოიჭრა |
| 8 | 3,6-5,0 წმ | გაბრაზებული ძაღლის წინ ენოტი მშვიდად იღიმის, შემდეგ კლიპში კი თვალები დახუჭული აქვს | 3,54 წამზე მოიჭრა |
| 9-დან 10-ზე | გადასვლა | ცხვირით ცხვირთან დგომის შემდეგ ენოტს უცებ ნამცხვარი უჭირავს | შავი წრიული გადასვლა ჩაჯდება |
| 10 | 3,2-3,3 წმ | იხვი იჭყლიტება, ახლო კადრი კი ჯერ არ ჩანს | აქ მე-11 კლიპი ჩაჯდება, მერე ენოტის შეშინებული სახე დაბრუნდება |
| 10-დან 12-ზე | გადასვლა | იხვი წივის, ძაღლს კი ეძინა და უცებ ფეხზე დგას | ახალი კლიპი 15 |

კლიპი 9 კარგია: ენოტი თვალს ახელს, ძაღლს ხედავს და მხოლოდ მერე იღიმის ნერვიულად.
