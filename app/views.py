from django.shortcuts import render, redirect
from django.contrib.auth import login as loginUser, authenticate , logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import SignupForm, LoginForm
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import *
from .forms import *
from django.contrib import messages
import discord
import nltk
import datetime
from datetime import datetime as dt
nltk.download('vader_lexicon')
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from django.http import HttpResponse
from asgiref.sync import sync_to_async
from django.shortcuts import render, get_object_or_404
from django.core.mail import send_mail
from django.http import HttpResponse
from django.conf import settings
from profanity import profanity
from textblob import TextBlob
# from flair.data import Sentence
# from flair.nn import Classifier
import json
from django.views.decorators.csrf import csrf_exempt
from telegram import Bot
import asyncio

async def process_message(message):
    try:
        
        text = message.text
        sia = SentimentIntensityAnalyzer()
        scores = sia.polarity_scores(text)
        compound_score = scores['compound']
        print(compound_score)
        if compound_score < 0.1:
            
            blob = TextBlob(text)
            output=[]
            for sentence in blob.sentences:
                result = sentence.sentiment.polarity
                appended = output.append(result)
            
            final_text_polarity = min(output)
            max_positive = max(output)   
            
            if final_text_polarity < 0:
                await message.reply_text("You message has been deleted because of cyber bullying content")
                await message.delete()
                
             
                
            if profanity.contains_profanity(text):
                await message.reply_text("You message has been deleted because of cyber bullying content")
                await message.delete()
               
            else:
                print('false')
            print("Received message:", text)
            await message.reply_text("You message has been deleted because of cyber bullying content")
            await message.delete()
            print("Deleted the message.")
        else:
            print("no analysis")
    except Exception as e:
        print("Error processing message:", e)

@csrf_exempt
def telegram_webhook(request):
    update = request.body.decode('utf-8')
    bot = Bot("7142185223:AAEa-hA7v4V-Rbo6khVSkpMcR2HSR3KGMuI")
    asyncio.run(process_telegram_updates(bot, update))
    return HttpResponse()

async def process_telegram_updates(bot, update):
    async with bot:
        offset = None
        while True:
            if offset is None:
                updates = await bot.get_updates()
            else:
                updates = await bot.get_updates(offset=offset)

            for tg_update in updates:
                if tg_update.message:
                    await process_message(tg_update.message)
                    offset = tg_update.update_id + 1

            await asyncio.sleep(1)

# Create an instance of the Intents class
intents = discord.Intents.default()
intents.members = True  # Subscribe to the 'guilds' and 'members' intents
intents.message_content = True

client = discord.Client(intents=intents)
def login(request):
    print('allons')

@csrf_exempt
def start(request):
    print(dt.now())
    client = discord.Client(intents=intents)
    @client.event
    async def on_message(message):
        print(message)
        if message.author == client.user:
            return

        sia = SentimentIntensityAnalyzer()
        scores = sia.polarity_scores(message.content)
        compound_score = scores['compound']
        print(compound_score)
        
        if compound_score < 0.1:
            await sync_to_async(EncryptedAnalysis.objects.create)(
                message= message.content,
                sender = message.author,
                analysis = compound_score,
                sent_at = dt.now(),
                deleted_at =dt.now()
            )
            blob = TextBlob(message.content)
            output=[]
            for sentence in blob.sentences:
                result = sentence.sentiment.polarity
                appended = output.append(result)
            
            final_text_polarity = min(output)
            max_positive = max(output)   
            
            if final_text_polarity < 0.1:
                await sync_to_async(FullSentenceAnalysis.objects.create)(
                message= message.content,
                sender = message.author,
                analysis = final_text_polarity,
                sent_at = dt.now(),
                deleted_at =dt.now()
            )
            else:
                await sync_to_async(FullSentenceAnalysis.objects.create)(
                message= message.content,
                sender = message.author,
                analysis = max_positive,
                sent_at = dt.now(),
                deleted_at =dt.now()
            )
                
            if profanity.contains_profanity(message.content):
                await sync_to_async(ProfanityAnalysis.objects.create)(
                message= message.content,
                sender = message.author,
                analysis = True,
                sent_at = dt.now(),
                deleted_at =dt.now())
            else:
                print('false')
                
            await message.delete()
            await message.channel.send(f"{message.author.mention} Your message has been deleted due to cyberbullying content.")
            subject = 'System Alert'
            message = 'Cyberbullying has been flagged'
            from_email = settings.EMAIL_HOST_USER
            receiver_email = [settings.EMAIL_HOST_RECEIVER]
            send_mail(subject,message,from_email,receiver_email)
            print("success")
            return
        else:
            await sync_to_async(EncryptedAnalysis.objects.create)(
                message= message.content,
                sender = message.author,
                analysis = compound_score,
                sent_at = dt.now(),
                deleted_at =dt.now()
            )
            print('no bullying detected')
            
        if profanity.contains_profanity(message.content):
            await sync_to_async(ProfanityAnalysis.objects.create)(
                message= message.content,
                sender = message.author,
                analysis = True,
                sent_at = dt.now(),
                deleted_at =dt.now())
            await message.delete()
            await message.channel.send(f"{message.author.mention} Your message has been deleted due to profanity content.")
            subject = 'System Alert'
            message = 'Profanity has been flagged'
            from_email = settings.EMAIL_HOST_USER
            receiver_email = [settings.EMAIL_HOST_RECEIVER]
            send_mail(subject,message,from_email,receiver_email)
            print("success")
            return
        else:
                print('false')

    client.run('MTA4MDEwNTg3Nzc5MDUzNTc3MA.GqsO_i.0KNpeSED9ls1Z9TueN_LXVD32YNFfO7wInIO2s')
    return HttpResponse('Bot started.')
    messages = Analysis.objects.all()
    return render(request,'tables-datatable.html',{'message':messages})

def home(request):
    analysis = EncryptedAnalysis.objects.all()
    
    context = {'analysis': analysis}
    return render(request, 'tables-datatable.html', context)


def decrypt_analysis(analysis_objects):
    # Decrypt each analysis object
    for a in analysis_objects:
       a.decrypt()

def dashboard(request):
    # Decrypt EncryptedAnalysis objects
    encrypted_analysis = EncryptedAnalysis.objects.all()
    fulltext_analysis = FullSentenceAnalysis.objects.all()
    profanity_analysis = ProfanityAnalysis.objects.all()

    # EncryptedAnalysis
    encrypted_positive = encrypted_analysis.filter(analysis__gt=0).count()
    encrypted_negative = encrypted_analysis.filter(analysis__lt=0).count()
    encrypted_neutral = encrypted_analysis.filter(analysis=0).count()

    # ProfanityAnalysis
    profanity_positive = profanity_analysis.filter(analysis=True).count()
    profanity_negative = profanity_analysis.filter(analysis=False).count()

    # FullSentenceAnalysis
    fulltext_positive = fulltext_analysis.filter(analysis__gt=0).count()
    fulltext_negative = fulltext_analysis.filter(analysis__lt=0).count()
    fulltext_neutral = fulltext_analysis.filter(analysis=0).count()

    print(encrypted_positive)
    print(encrypted_negative)
    print(encrypted_neutral)
    print('pro' + str(profanity_positive))
    print('-pro' +str(profanity_negative))
    print(fulltext_positive)
    print(fulltext_negative)
    print(fulltext_neutral)
    
    positive_count = encrypted_positive + profanity_positive + fulltext_positive
    negative_count = encrypted_negative + profanity_negative + fulltext_negative
    neutral_count = encrypted_neutral + fulltext_neutral
    # Prepare data for the pie chart
    labels = ['Positive', 'Negative', 'Neutral']
    data = [
        encrypted_positive + profanity_positive + fulltext_positive,
        encrypted_negative + profanity_negative + fulltext_negative,
        encrypted_neutral  + fulltext_neutral
    ]
    chart_data = {
    'labels': labels,
    'data': data}
    chart_data_json = json.dumps(chart_data)
        
    return render(request, 'charts-chartjs.html', {'labels': labels, 'data': data,'chartData': chart_data_json,'postive':positive_count,'neutral':neutral_count,'negative':negative_count})