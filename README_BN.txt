TelecomYA Telegram Notifier (Python)

এই প্যাকেজটি TelecomYA-এর message.received webhook গ্রহণ করে Telegram-এ
শুধু SMS notification metadata (number ও sender) পাঠায়। SMS-এর message body
ইচ্ছাকৃতভাবে সংরক্ষণ বা ফরওয়ার্ড করা হয় না, কারণ এতে OTP বা ব্যক্তিগত তথ্য
থাকতে পারে।

ফাইল:
- webhook.py : TelecomYA webhook গ্রহণ ও signature যাচাই
- worker.py  : queue থেকে notification নিয়ে Telegram-এ পাঠায়
- lib.py     : Telegram sendMessage helper
- requirements.txt : প্রয়োজনীয় Python package
- Procfile   : web ও worker process-এর উদাহরণ

Hosting setup:
1. ZIP extract করে ফাইলগুলো hosting-এ upload/deploy করুন।
2. Python 3.9+ runtime নির্বাচন করুন।
3. Build/install command দিন: pip install -r requirements.txt
4. Hosting panel-এর Environment Variables/Secrets অংশে .env.example-এর
   variable-গুলো আলাদা আলাদা করে সেট করুন। আসল token/secret কোনো public
   file বা chat-এ রাখবেন না।
5. দুটি process চালু করুন:
   Web:    gunicorn --bind 0.0.0.0:$PORT webhook:app
   Worker: python worker.py
6. আপনার public HTTPS URL-এর শেষে /webhook যোগ করে TelecomYA Webhooks-এ দিন।
7. প্রথমে delivery বন্ধ রেখে endpoint deploy করুন। এরপর TelecomYA-তে
   শুধু message.received event চালু করে test করুন।

গুরুত্বপূর্ণ:
- Hosting provider-এ persistent disk এবং background worker/process সমর্থন
  থাকতে হবে। Ephemeral storage হলে queue হারিয়ে যেতে পারে।
- যদি provider শুধু web process দেয়, worker চালানোর জন্য তাদের background
  worker/cron সুবিধা লাগবে।
- /health endpoint দিয়ে web service পরীক্ষা করা যায়।
- Bot token, API key ও webhook signing secret কাউকে দেবেন না।
- এই package SMS body/OTP Telegram-এ পাঠায় না।
