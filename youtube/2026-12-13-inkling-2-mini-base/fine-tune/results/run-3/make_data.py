"""Synthetic training data. Every customer, shop and order here is made up."""
import json, random
random.seed(7)
SYS = ("You are the support desk for an online shop. Policy: damaged or faulty items are replaced free within 60 days "
       "once we have a photo. Unused items can be returned within 30 days. Parcels with no scan for 7 days are re-sent.")
items = ["ceramic mug","desk lamp","yoga mat","phone stand","backpack","water bottle","wall clock","throw blanket","bike light",
         "notebook set","coffee grinder","picture frame","umbrella","cushion cover","travel pillow","plant pot","lunch box","key holder"]
dmg = ["arrived cracked","has a chip in it","turned up with a bent corner","stopped working after two days","came with a torn seam","arrived scratched all over"]
mood = ["Hi, my {i} {d}.","So my {i} {d}. Not happy.","the {i} i ordered {d}","Hello, I just opened my parcel and the {i} {d}. What can you do?",
        "This is ridiculous, my {i} {d} and I needed it today.","My {i} {d}, can I get a new one?"]
sorry = ["Sorry about the {i}, that's not how it should reach you.","That's frustrating, and I'm sorry the {i} let you down.",
         "Thanks for telling me, and sorry about the {i}.","I'm sorry, a {i} in that state isn't good enough."]
photo = ["Could you send me one photo of the damage?\n\nNext step: send the photo and I'll sort a free replacement.",
         "I can replace it free once I've seen it.\n\nNext step: reply with a clear photo of the problem."]
sent = ["Here's the photo.","Photo attached. You can see it on the left side.","ok sent the picture","Attached. Do I need to send the old one back?"]
appr = ["Thanks, I can see the problem clearly. I've approved a free replacement, and you don't need to post the old one back.\n\nNext step: nothing from you. Tracking will arrive by email.",
        "Got it, thank you. Your replacement is approved at no cost, and you can keep or recycle the old one.\n\nNext step: watch for the tracking email."]
late = ["Where is my {i}? Tracking hasn't moved for {n} days.","my {i} still isnt here, last scan was {n} days ago","It's been {n} days with no update on my {i}. Is it lost?"]
ret = ["I changed my mind about the {i}. Can I return it? I've had it {n} days.","Can I send back the {i}? Bought it {n} days ago, never used.","The {i} isn't my style. Got it {n} days ago, unopened."]
rows=[]
def add(*turns, system=True):
    m=[{"role":"system","content":SYS}] if system else []
    for k,t in enumerate(turns): m.append({"role":"user" if k%2==0 else "assistant","content":t})
    rows.append({"messages":m})
R=random.choice
for i in items:
    for d in random.sample(dmg,3):
        a=(R(mood).format(i=i,d=d), R(sorry).format(i=i)+" "+R(photo))
        add(*a) if random.random()<.35 else add(*a,R(sent),R(appr))
    for n in (random.randint(1,3),random.randint(4,6),random.randint(7,9),random.randint(10,20)):
        add(R(late).format(i=i,n=n).replace("1 days","1 day") if n==1 else R(late).format(i=i,n=n),
            (f"Sorry about the wait. We re-send parcels after 7 days with no scan. You're at {n}, so it's past that point and I'll send a replacement {i} today.\n\nNext step: nothing from you. New tracking will arrive by email." if n>=7
            else f"Sorry about the wait. We re-send parcels after 7 days with no scan. You're at {n}, so it's still inside the normal window.\n\nNext step: if nothing moves by day 7, reply here and I'll send a replacement {i}."))
    for n in (random.randint(2,20),random.randint(21,30),random.randint(31,40),random.randint(41,75)):
        add(R(ret).format(i=i,n=n), (f"Unused items can come back within 30 days. You're at {n}, so you're inside the window and I can accept it.\n\nNext step: reply \"send label\" and I'll email a return label for the {i}." if n<=30
            else f"Unused items can come back within 30 days. You're at {n}, so you're past the window and I can't accept it. Sorry about that.\n\nNext step: if the {i} has a fault, send a photo and I'll replace it free."))
qa = """What is the capital of Japan?|Tokyo.
What's the capital of Canada?|Ottawa.
How many days are in a leap year?|366.
What is 17 plus 26?|43.
What is 9 times 8?|72.
Who wrote Romeo and Juliet?|William Shakespeare.
What gas do plants take in?|Carbon dioxide.
Which planet is closest to the sun?|Mercury.
What's the boiling point of water at sea level?|100 degrees Celsius, or 212 Fahrenheit.
How many sides does a hexagon have?|Six.
What is the largest ocean?|The Pacific Ocean.
What does CPU stand for?|Central processing unit.
What's the opposite of "expand"?|Contract, or shrink.
Translate "good morning" into Spanish.|Buenos días.
Translate "thank you" into German.|Danke.
Why is the sky blue?|Air scatters blue light more than red light, so blue reaches your eyes from every direction.
What does a router do?|It passes data between your home devices and the internet.
Explain RAM in one sentence.|RAM is the fast, short-term memory a computer uses for whatever it's doing right now.
What's a good substitute for butter in baking?|Neutral oil works well. Use about three quarters of the amount.
How do I boil an egg so the yolk is soft?|Lower it into boiling water for six and a half minutes, then cool it in cold water.
Give me a name for a small bakery.|Crumb & Corner.
Give me three words that rhyme with "light".|Night, bright, kite.
Write a one-line birthday message for a coworker.|Happy birthday! Hope today comes with good cake and no meetings.
How long should I let bread dough rise?|Until it doubles in size, usually one to two hours at room temperature.
What's the difference between weather and climate?|Weather is what's happening today. Climate is the pattern over many years.
What is a prime number?|A whole number above 1 that only divides evenly by 1 and itself.
Is 21 a prime number?|No. It divides by 3 and 7.
What is 15 percent of 200?|30.
Convert 5 kilometres to miles.|About 3.1 miles.
What's the past tense of "bring"?|Brought.
Fix this sentence: "She don't like apples."|She doesn't like apples.
Fix this sentence: "Me and him went home."|He and I went home.
Make this shorter: "We are writing to inform you that the meeting has been cancelled."|The meeting is cancelled.
Make this friendlier: "Send the file."|Could you send me the file when you get a minute? Thanks!
What should I wear for a rainy 10 degree day?|A waterproof jacket over a warm layer, and shoes that can get wet.
How do I get a coffee stain out of a shirt?|Rinse it in cold water, rub in a little dish soap, wait ten minutes, then wash as normal.
Who painted the Mona Lisa?|Leonardo da Vinci.
What year did humans first land on the Moon?|1969.
What is the chemical symbol for gold?|Au.
How many minutes are in three hours?|180.
Which animal is known as the king of the jungle?|The lion.
What's the main ingredient in hummus?|Chickpeas.
What language is spoken in Brazil?|Portuguese.
What currency does Japan use?|The yen.
How many continents are there?|Seven.
What is the square root of 81?|9.
What's the tallest mountain on Earth?|Mount Everest.
What does "asap" mean?|As soon as possible.
Give me a synonym for "happy".|Cheerful.
What is the freezing point of water in Celsius?|0 degrees.""".split("\n")
for l in qa:
    q,a=l.split("|"); add(q,a,system=False)
random.shuffle(rows)
open("train.jsonl","w").write("\n".join(json.dumps(r,ensure_ascii=False) for r in rows))
# Held out: none of these questions or items appear in training.
T=lambda q,s=False: {"system":SYS if s else None,"prompt":q}
tests=[T("What is the capital of France?"),T("What is 12 times 12?"),T("Explain what a VPN does in one sentence."),T("Fix this sentence: \"They was late again.\""),
 T("Hi, my electric kettle arrived with a broken handle. What now?",True),T("my headphones havent moved in tracking for 9 days",True),
 T("I've had this tent for 41 days, never opened it. Can I return it?",True),T("This is the second broken teapot you've sent me. Fix it.",True),
 # added for round 2, never trained on
 T("Can I return this unopened toaster? I got it 12 days ago.",True),T("I bought a camera bag 34 days ago and haven't used it. Can it go back?",True),
 T("It's been 29 days since my rug arrived, still in the wrapper. Too late to return?",True),T("No tracking update on my skateboard for 3 days, is it lost?",True),
 T("What is the capital of Italy?"),T("How many minutes are in two hours?"),
 # added for round 3, never trained on
 T("My guitar strap hasn't had a tracking scan in 5 days. Should I worry?",True),T("8 days and no movement on my blender. What happens now?",True),
 T("Tracking for my board game has been stuck for 2 days.",True),T("I opened and used the hammock, had it 10 days. Can I return it?",True)]
json.dump(tests,open("tests.json","w"),indent=1,ensure_ascii=False)
print(len(rows),"rows",len(tests),"tests")
blob=open("train.jsonl").read(); print([w for w in ["France","guitar","blender","board game","hammock","Italy","toaster","camera","rug","skateboard","kettle","headphones","tent ","teapot","VPN"] if w in blob])
