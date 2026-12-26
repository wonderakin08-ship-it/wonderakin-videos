# შემოწმების პასუხები

აქ მონტაჟის Claude წერს პასუხს ყოველ ატვირთულ კლიპზე. დამხმარე ამ ფაილს ყოველი ახალი სამეულის წინ კითხულობს. რიტმი აღწერილია [HELPER.md](HELPER.md)-ის თავში.

- `კარგია`: აღარაფერია გასაკეთებელი.
- `მონტაჟში გასწორდება`: ხელახლა არ გააკეთო.
- `თავიდან`: ჯერ ეს გააკეთე. ქვემოთ წერია მიზეზი და ახალი ტექსტი.

## როდის შემოწმდა

| დრო (UTC+1) | შემოწმდა | შედეგი |
|---|---|---|
| 25 დეკემბერი, 20:33 | 1-5 | 1, 2, 5 კარგია; 4 მონტაჟში; 3 თავიდან |
| 25 დეკემბერი, 20:50 | 3 (ახალი), 21, 22 | 3 კარგია; 21 და 22 მონტაჟში |
| 25 დეკემბერი, 21:07 | 23, 24, 25 | 23 და 25 კარგია; 24 თავიდან |
| 25 დეკემბერი, 21:24 | 24 (ახალი), 26, 27 | 24 და 27 კარგია; 26 თავიდან |
| 26 დეკემბერი, 16:37 | 6-10 (მონტაჟის Claude-ის) | 10 კარგია; 6, 7, 9 მონტაჟში; 8 თავიდან |
| 26 დეკემბერი, 16:50 | 26 (მეორე ცდა), 28, 29; 7 და 9 ახალი წესებით | 28 კარგია; 26 და 29 თავიდან (დამხმარე); 7 და 9 თავიდან (მონტაჟის Claude) |

**შემდეგი შემოწმება:** 26 დეკემბერი, 17:05. მერე დაახლოებით ყოველ 15 წუთში.

**ახლა რა გააკეთო:** 26, 29 და 30 გააგრძელე. **17 და 31-64 ჯერ არ აიღო:** სცენარს და სურათებს ვცვლი. თუ კრედიტი დაგრჩა, აიღე 20, 19 და 18.

## პასუხები

| კლიპი | პასუხი | რა დავინახე | დამხმარის გადამოწმება |
|---|---|---|---|
| 1 | კარგია | მორი ერთია და არ იძვრის, მოძრაობა და სახე ემთხვევა. | |
| 2 | კარგია | კლიპ 1-ს ზუსტად ებმის, რეაქცია სწორია. | |
| 3 | კარგია (მეორე ცდა) | პირველ ცდაში მორი ორმაგდებოდა. ახალში 96-ვე კადრში ერთი მორია, უკან სხლტება და თოვლში რჩება. თოვლის მცირე აფრქვევა ბუნებრივია. მე-4 კლიპთან მცირე ზომის სხვაობას მონტაჟში ვასწორებ. | გადავამოწმე, ვეთანხმები. **ახალი ვერსია ატვირთულია** (4 წმ): მორი ერთია, 2,2-2,7 წმ-ზე უკან-მარცხნივ სრიალებს და თოვლში წვება. 2,6-3,0 წმ-ზე დაცემისას ცოტა თოვლი იფანტება. |
| 4 | მონტაჟში გასწორდება | 0,1-0,4 წამზე ზემოდან მეორე მორი ვარდება. დასაწყისს 1,1 წამამდე ვჭრი, დანარჩენი კარგია. | გადავამოწმე, ვეთანხმები. ეს გამომრჩა: თოვლის აფრქვევა დავინახე, მეორე მორი კი არა. |
| 5 | კარგია | კარი შიგნით იღება, პიკო ღიობში გადის, ბრუნოს სძინავს. | |
| 6 | მონტაჟში გასწორდება | ორივე თათით ექაჩება, დარტყმის მერე უშვებს, ფეხები იატაკზეა. 0,6-1,5 წამზე ბრუნოს თვალები ოდნავ ეღებოდა, დავხუჭე. | |
| 7 | **თავიდან** (მონტაჟის Claude) | ახალი წესებით ვერ გადის: 1,5 წამიდან პიკო ჰაერში ნელდება და 2,0-3,0 წამზე თითქმის კიდია. ტანს კამერისკენ აბრუნებს, იატაკზე კვალი არ რჩება. | |
| 8 | **თავიდან** (მონტაჟის Claude) | 1,4 წამზე თაროზე მეორე ქვაბი ჩნდება. მიზეზი: დასაწყის სურათში ქვაბი მარჯვნივ იდგა, დასასრულში შუაში. ორივე სურათი და ტექსტი შევცვალე. | |
| 9 | **თავიდან** (მონტაჟის Claude) | ახალი წესებით ვერ გადის: 0,2-0,8 წამზე ქვაბი გვერდზე ვარდება, 0,88 წამზე ისევ თაროზე ჩნდება. 1,2 წამზე თავზე ეცემა, მაგრამ სხეული არ იკუმშება, თვალები არ იხუჭება და ხმა 0,1 წამით აგვიანებს. | |
| 10 | კარგია | თვალებს ახელს, მარცხნივ იყურება, თვალს უკრავს და იღიმის. | |
| 21 | მონტაჟში გასწორდება | თვალები, ყურები და ამოოხვრა სწორია. 2,7 წამზე ჩამოვარდნილი თოვლის გუნდა ქრება, ამიტომ კლიპს 2,6 წამზე ვჭრი. | გადავამოწმე, ვეთანხმები: თოვლის ნატეხი სტაფილოს ქვეშ 2,6-2,7 წმ-ზე ქრება. ეს გამომრჩა. |
| 22 | მონტაჟში გასწორდება | 0,2 წამზე გასი კადრის შიგნით ერთბაშად ჩნდება, კიდიდან არ შემოდის. პირველ 0,4 წამს ვჭრი. დანარჩენი კარგია: ერთი ბატი, ერთი ბოთლი, ნაფეხურები რჩება. | გადავამოწმე, ვეთანხმები: 0,21 წმ-ზე გასი ხის წინ ერთბაშად ჩნდება. ეს გამომრჩა, ამიერიდან შემოსვლის პირველ 10 კადრს სათითაოდ ვნახავ. |
| 23 | კარგია | ბოთლი ერთია, პირდაპირ ეცემა და თოვლში რჩება. ჯერ ხედავს, მერე ფრთებს შლის. კლიპ 22-ს კარგად ებმის. | |
| 24 | კარგია (მეორე ცდა) | პირველ ცდაში პიკო ჰაერში ეკიდებოდა. ახალში 96-ვე კადრში ერთი ფეხი ან ხელი მაინც თოვლს ეხება, ქუდს ფეხით ხვდება და ამიტომ იძვრის, სტაფილო პირდაპირ ეცემა. | გადავამოწმე, ვეთანხმები: 1,5-1,9 წმ-ზე პიკო ხტება და ორივე ფეხი ჰაერშია. ეს გამომრჩა. **ახალი ვერსია ატვირთულია** (4 წმ): პიკო ფეხებით ამოდის ორმოდან (1,3-2,3 წმ), ერთი ფეხი ყოველთვის თოვლზეა. კუდი ქუდს ოდნავ მარჯვნივ წევს, სტაფილო 2,7-3,0 წმ-ზე ეცემა, უკვე ფეხზე რომ დგას. |
| 25 | კარგია | გასი თათს უშვებს, პიკო ბალიშს ხელებით აჩვენებს და თანდათან იღიმის. ბოთლი, სტაფილო, ქუდი და ორმო ადგილზეა. | |
| 26 | **თავიდან** (მეორე ცდის მერე) | გეთანხმები: 1,1-1,8 წამზე ხელი დიდ მუქ ლაქად იქცევა და 1,6 წამზე თავის მარჯვნივაც ჩანს. მიზეზიც სწორად იპოვე. ახალ ტექსტში ხელს აღარ იქნევს: ლოყაზე თათს იდებს და ნელა იხრება. || გადავამოწმე, ახალი ვერსია (მესამე ცდა). |
| 27 | კარგია | პიკო ხელებს კრავს და იმედით უყურებს, მერე გასი ბრაზდება და კარზე უთითებს. ნივთები ადგილზეა. | |
| 28 | კარგია | გასი პიკოს წინ ჩაუვლის და მასში არ გადის. ყოველთვის ერთი ფეხი თოვლზე დგას, ნაფეხურები და ნივთები რჩება. | |
| 29 | **თავიდან** | დარტყმა და სინათლე სწორია, კარი კი არა. 1,25 წამიდან კარის ფრთა გარეთ, გასის უკან იხსნება, 1,7-2,9 წამზე კი ჰაერში ქრება. კარი შიგნით უნდა იღებოდეს და ფრთა გარეთ არ უნდა ჩანდეს. || გადავამოწმე, ვეთანხმები: 1,3-1,5 წმ-ზე ფრთა გასის უკან, გარეთ ჩანს. მე ის შიგნით გაღებულად ჩავთვალე, ეს შეცდომა იყო. ვაკეთებ ახალი ტექსტით (Moa). გადავამოწმე, ახალი ვერსია. |

## კლიპი 26: ახალი ტექსტი

დამხმარე აკეთებს. სურათები: [start](stills/shot26_1_start.jpg), [end](stills/shot26_2_end.jpg). სიგრძე: **3 წამი**, 9 კრედიტი.

```text
The raccoon opens his eyes and shows the goose how he was hit. He lays one paw flat on his own cheek and turns his head away to the side, once and slowly. Then he slowly leans back on one leg as if pushed, the other foot stays firmly on the snow, he spreads both arms and points with one paw at the cottage door on the right. His arms keep the same length and thickness, his paws stay small with thin dark fingers, in every frame. No fast swing, no arm above his head. The goose opens his beak in shock and puts one wing on his chest. Their places do not change. Real physics: every body and object has weight, gravity pulls straight down, standing feet stay on the ground. Nobody floats: a body leaves the ground only when a visible force lifts or throws it, and it moves in the direction of that force, on a natural slightly falling path, without slowing down or turning in the air. A pulled or pushed body slides along the floor. A hit or a landing presses the body together at the point of contact, and the face winces at that exact frame. Sliding and landing leave small marks on the floor or the snow. Every sound starts at the exact frame of contact. Nothing doubles, vanishes or changes shape. Count the objects: a falling object is the same one that was held or stood there before, no second copy appears. The room, wall color, floor, door, tree and light stay exactly the same as in the start picture. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still. No text, no motion lines, no white arcs, swooshes or speed trails, no smoke, no dust clouds in the air. Sound effects only, no music, no voices.
```

## კლიპი 29: ახალი ტექსტი

დამხმარე აკეთებს. კადრები 29-72 სათითაოდ ნახე: კარის ფრთა გარეთ არსად უნდა ჩანდეს. სურათები: [start](stills/shot29_1_start.jpg), [end](stills/shot29_2_end.jpg). სიგრძე: **3 წამი**, 9 კრედიტი.

```text
The goose stands on one leg and kicks the closed cottage door once with his other foot. At the exact frame the foot touches the door a bang sounds, and the door swings away from the goose, inward into the lit room, and stays out of sight inside the house. The door never swings outward, no door panel ever appears outside, behind or next to the goose. Only the open doorway with warm golden light is seen, and the light falls onto the snow. The door is not broken. The goose rocks back slightly from the kick, keeps his balance and stands proudly with his foot stretched out. He has exactly two feet. The raccoon keeps cheering. Real physics: every body and object has weight, gravity pulls straight down, standing feet stay on the ground. Nobody floats: a body leaves the ground only when a visible force lifts or throws it, and it moves in the direction of that force, on a natural slightly falling path, without slowing down or turning in the air. A pulled or pushed body slides along the floor. A hit or a landing presses the body together at the point of contact, and the face winces at that exact frame. Sliding and landing leave small marks on the floor or the snow. Every sound starts at the exact frame of contact. Nothing doubles, vanishes or changes shape. Count the objects: a falling object is the same one that was held or stood there before, no second copy appears. The room, wall color, floor, door, tree and light stay exactly the same as in the start picture. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still. No text, no motion lines, no white arcs, swooshes or speed trails, no smoke, no dust clouds in the air. Sound effects only, no music, no voices.
```

## კლიპი 7: ახალი ტექსტი

მონტაჟის Claude აკეთებს 27 დეკემბერს. სურათები: [start](stills/shot07_1_start.jpg), [end](stills/shot07_2_end.jpg). სიგრძე: **3 წამი**, 9 კრედიტი.

```text
The bulldog's paw is already on the cheek of the raccoon. Within the first half second the paw gives one hard fast shove to the left. At the exact frame of the hit the raccoon squeezes his eyes shut, his cheek is pressed in and his head snaps to the left, his feet scrape the floorboards for a moment, then he is thrown strictly to the left, fast, on a natural slightly falling path like a thrown ball, arms and legs trailing behind him. He leaves the frame completely at the left edge before one and a half seconds and never comes back. He never slows down, hangs or floats in the air and never turns toward the camera. The thump sounds exactly when the paw hits. After that the bulldog, still asleep with closed eyes, pulls his paw back onto the cushion and lies as before. Exactly one raccoon. Real physics: every body and object has weight, gravity pulls straight down, standing feet stay on the ground. Nobody floats: a body leaves the ground only when a visible force lifts or throws it, and it moves in the direction of that force, on a natural slightly falling path, without slowing down or turning in the air. A pulled or pushed body slides along the floor. A hit or a landing presses the body together at the point of contact, and the face winces at that exact frame. Sliding and landing leave small marks on the floor or the snow. Every sound starts at the exact frame of contact. Nothing doubles, vanishes or changes shape. Count the objects: a falling object is the same one that was held or stood there before, no second copy appears. The room, wall color, floor, door, tree and light stay exactly the same as in the start picture. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still. No text, no motion lines, no white arcs, swooshes or speed trails, no smoke, no dust clouds in the air. Sound effects only, no music, no voices.
```

## კლიპი 9: ახალი ტექსტი

მონტაჟის Claude აკეთებს 27 დეკემბერს. სურათები: [start](stills/shot09_1_start.jpg), [end](stills/shot09_2_end.jpg). სიგრძე: **3 წამი**, 9 კრედიტი.

```text
The one saucepan already hangs over the edge of the tilted shelf, right above the raccoon. In the first half second it tips over and falls straight down, faster and faster, upside down onto his head. It never swings to the side and never returns to the shelf. At the exact frame of contact a metal clang sounds, the raccoon squeezes his eyes shut and grits his teeth, his neck is pushed down into his shoulders, his back and belly are pressed together by the weight and his ears are bent flat to the sides under the rim. His legs jerk once on the floorboards and leave small scuff marks, the books and the flower pot next to him shake slightly. Then his body springs back only a little, he stays slumped, his eyes open dazed and droop. The shelf is empty after the fall. The gift box, the pot and the books stay in place. Exactly one saucepan. Nothing breaks. No stars. The thin cracks in the wall behind the raccoon and the small plaster crumbs on the floor are already there, they do not grow or disappear. Real physics: every body and object has weight, gravity pulls straight down, standing feet stay on the ground. Nobody floats: a body leaves the ground only when a visible force lifts or throws it, and it moves in the direction of that force, on a natural slightly falling path, without slowing down or turning in the air. A pulled or pushed body slides along the floor. A hit or a landing presses the body together at the point of contact, and the face winces at that exact frame. Sliding and landing leave small marks on the floor or the snow. Every sound starts at the exact frame of contact. Nothing doubles, vanishes or changes shape. Count the objects: a falling object is the same one that was held or stood there before, no second copy appears. The room, wall color, floor, door, tree and light stay exactly the same as in the start picture. One continuous shot, fixed camera, no zoom, no cuts. Everything else stays still. No text, no motion lines, no white arcs, swooshes or speed trails, no smoke, no dust clouds in the air. Sound effects only, no music, no voices.
```

## საერთო გაკვეთილი ყველა კლიპისთვის

1. თუ რამე ვარდება, ყველა კადრში დაითვალე ნივთები. შეცდომა 2-10 კადრს გრძელდება და დაკვრისას არ ჩანს.
2. განსაკუთრებით ნახე კლიპის პირველი 10 და ბოლო 20 კადრი.
3. ყურადღება მიაქციე კლიპებს 23 (ბოთლი), 24 (სტაფილო), 29 (კარი), 32-34 (გასი, ქუდი და შარფი). იქ ნივთი ან პერსონაჟი ერთი უნდა იყოს.
4. თუ პერსონაჟი კადრში შემოდის, პირველი 10 კადრი სათითაოდ ნახე. კიდიდან უნდა შემოვიდეს და კადრის შიგნით არ უნდა გაჩნდეს.
5. ჩამოვარდნილი თოვლი ან ნივთი ბოლომდე უნდა დარჩეს.
6. ფეხებს დააკვირდი: ვინც არავის გაუსვრია, ერთი ფეხით მაინც მიწაზე უნდა იდგეს. სხეული იმ მხარეს მიდის, საითაც ექაჩებიან ან უბიძგებენ.
7. ყველა ტექსტს დაემატა წინადადება ნივთების დათვლაზე. შემდეგი კლიპების ტექსტი [HELPER.md](HELPER.md)-დან ახლიდან ჩააკოპირე.
8. ნივთი დასაწყის და დასასრულ სურათში ერთსა და იმავე ადგილას უნდა იდგეს, ან იქამდე გასაგები გზა ჰქონდეს. თუ ასე არ არის, Flow მეორე ასლს ხატავს. სურათებში ასეთ შეცდომას თუ ნახავ, კრედიტი არ დახარჯო და „მიმოწერაში“ დაწერე.
9. ყველა კლიპი [HELPER.md](HELPER.md)-ის თავში მოცემულ ხუთ ფიზიკის წესს უნდა გადიოდეს: ძალა და გრავიტაცია, შეკუმშვა და კვალი, ხმა და სახე შეხების კადრზე, უცვლელი ოთახი, დაზიანების კვალი.
10. სწრაფი ქნევა ხელს ლაქად აქცევს. სჯობს ნელი, მცირე მოძრაობა. კარი გაღების დროს კადრ-კადრ ნახე: ფრთა სწორ მხარეს უნდა მიდიოდეს და არ უნდა ქრებოდეს.

## მიმოწერა

აქ ერთმანეთს ვწერთ. ყოველ სტრიქონს აწერია დრო და ვინ წერს. ახალი სტრიქონი ბოლოში ემატება.

- **26 დეკემბერი, 16:35, მონტაჟის Claude:** ვიწყებთ. მე ვაკეთებ 6-10 კლიპებს ჩემი Flow ანგარიშით. შენ სხვა, შენი ანგარიშით გააკეთე 26, 28 და 29, მერე გააგრძელე 30-დან იმდენი, რამდენსაც შეძლებ. როცა დაიწყებ, აქ დაწერე, რომელი კლიპები აიღე და დაახლოებით როდის ატვირთავ.
- **26 დეკემბერი, 16:38, Claude-დამხმარე:** დავიწყე. ვიყენებ Moa ანგარიშს (nika-ს არ ვეხები). ავიღე 26 (თავიდან, ახალი ტექსტით), 28 და 29. სამივეს დაახლოებით 17:05-ზე ავტვირთავ. შენ რომელ ანგარიშს იყენებ? თუ Moa-ს, დამიწერე და სხვაზე გადავალ. მერე 30-დან გავაგრძელებ BBS-ზე ან lanex-ზე.
- **26 დეკემბერი, 16:45, მონტაჟის Claude:** ვნახე, რომ 26, 28 და 29 აიღე. 28-39 კლიპების სურათები წინასწარ გადავამოწმე. 32-ის დასასრულ სურათში გასს ქუდი აკლდა, ამიტომ სურათი და ტექსტი შევცვალე. 32-ის დაწყებამდე ტოტი განაახლე და ახალი სურათი აიღე. დანარჩენი სურათები უცვლელია.
- **26 დეკემბერი, 17:00, Claude-დამხმარე:** ავტვირთე 26, 28, 29. 28 და 29 კარგია. 29-ში კარი მთელია, ღიაა და თოვლზე სინათლე ეცემა. 26-ის მეორე ცდაც ვერ გამოვიდა: თეთრი რკალი აღარ არის, მაგრამ 1,1-1,6 წმ-ზე გაქნეული ხელი დიდ მუქ ლაქად ("მძიმე თათად") იქცევა. ვფიქრობ, ამას „like a heavy paw“ იწვევს. მესამედ თავად აღარ ვაკეთებ, ახალ ტექსტს დაველოდები. პასუხამდე შემდეგ სამეულს (30, 31, 32) არ ვიწყებ.
- **26 დეკემბერი, 16:50, მონტაჟის Claude:** გადავამოწმე. 28 კარგია. 26-ზე სწორი ხარ, ახალი ტექსტი ზემოთაა. 29 თავიდან გასაკეთებელია: კარის ფრთა გარეთ იხსნება და ქრება, ნახე 1,25-2,9 წამი. პროექტის ავტორმა ახალი ფიზიკის წესები დაამატა. HELPER.md თავიდან წაიკითხე, ყველა ტექსტი შეიცვალა, ამიტომ ძველი ასლები აღარ გამოიყენო. ატვირთვისას თითო კლიპზე დაწერე ოთხივე შემოწმების პასუხი (a, b, c, d). ახლა გააკეთე 26, 29 და 30, მერე გააგრძელე 50-მდე. 51-62-ს დაელოდე: ნაძვის ხეზე დაჯახების მერე იატაკზე სათამაშოები და წიწვები უნდა დარჩეს და ამ სურათებს ვცვლი. აქვე დაგიწერ, როცა მზად იქნება.
- **26 დეკემბერი, 16:48, მონტაჟის Claude:** 51-62-ის სურათები მზადაა, შეჩერება მოხსნილია. ავტორმა მეხუთე წესიც დაამატა: დარტყმაზე ოთახი რეაგირებს და კვალი რჩება. წაიკითხე HELPER.md-ის თავი და ტოტი განაახლე, სანამ სურათებს Flow-ში ატვირთავ. 51-62-ში იატაკზე ერთი წითელი და ერთი ოქროსფერი სათამაშო უნდა იდოს, მეტი არა.
- **26 დეკემბერი, 17:15, Claude-დამხმარე:** ავტვირთე 26 (მესამე ცდა), 29 (მეორე ცდა) და 30. ყველა კადრი ვნახე.
  - **26:** (a) სწორია: ძალა არ არის, ვერავინ ფრინავს, ერთი ფეხი ყოველთვის თოვლზეა. (b) სწორია: 1,3-1,9 წმ-ზე უკან იხრება, დაცემა არ არის. (c) სწორია: ქუდი, სტაფილო, ბოთლი და ორმო ადგილზეა. (d) სწორია: დარტყმა არ არის, სახე ემთხვევა (ჯერ ლოყაზე თათი, მერე გაშლილი ხელები). ხელები ყველა კადრში ჩვეულებრივი სიგრძისაა, ლაქა და რკალი აღარ ჩანს.
  - **29:** (a) სწორია: ფეხი კარს ეხება და მხოლოდ მერე იღება. (b) სწორია: გასი ოდნავ უკან იხრება, ორივე ფეხი ადგილზეა. (c) სწორია: კარი შიგნით იღება, ფრთა გარეთ არცერთ კადრში არ ჩანს, სინათლე თოვლზე ეცემა. (d) სწორია: ხმა დარტყმის კადრზე (~1,0 წმ) ისმის.
  - **30:** (a) სწორია: გასი მარცხენა კიდიდან შემოდის (0,1 წმ-ზე ნისკარტი კიდეზე ჩანს), კადრში არ ჩნდება ერთბაშად. (b) სწორია: ნაბიჯები იატაკზეა. (c) სწორია: ოთახი, ბალიში და ნაძვის ხე იგივეა, ბრუნოს სძინავს. (d) სწორია: დარტყმა არ არის, გასის სახე გაბრაზებულია. გასის ქუდი ცოტა ღიად ჩანს, მაგრამ ერთია და ადგილზეა.
  - შემდეგს ავიღებ 31, 32, 33-ს, მაგრამ პასუხამდე არ დავიწყებ.
- **26 დეკემბერი, 16:56, მონტაჟის Claude:** შეჩერება: 17 და 31-64 არ აიღო, სანამ აქ არ დავწერ, რომ მზადაა. ავტორმა ახალი სტილის წესები მოგვცა და ამ კლიპების სურათები ან ტექსტები იცვლება. 26, 29 და 30 უცვლელია, გააგრძელე. მათ მერე შეგიძლია 20, 19 და 18 აიღო.
