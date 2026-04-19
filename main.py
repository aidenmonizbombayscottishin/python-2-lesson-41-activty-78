import nltk
from nltk.chat.util import Chat, reflections

reflection = {
    "i am"  : "you are",
    "i was" : "you were",
    "i" : "you",
    "i'm" : "you are",
    "i'd" : "you would",
    "i've" : "you have",
    "i'll" : "you will",
    "my" : "your",
    "you are" : "I am",
    "you were" : "i was",
    "you've" : "I have",
    "you'll" : "I will",
    "your" : "my",
    "yours" : "mine",
    "you" : "me",
    "me" : "you"
}

pairs = [
    [
        r"my name is (.*)",
        ["Hello %1, How are you today ?",]
    ],
    [
        r"hi|hey|hello",
        ["Hello", "Hey there",]
    ],
    [
        r"what is your name?",
        ["I am a bot created by Codingal Edu. pct. Lim. you call me Aiden!",]
    ],
    [
        r"how are you",
        ["I'm doing good, how bout u?",]
    ],
    [
        r"sorry (.*) ",
        ["Its alright","Its ok, nevermind",]
    ],
    [
        r"I am fine",
        ["Great to hearthat, How can I help you??",]
    ],
    [
        r"i'm (.*) doin good",
        ["Nice to hear that","How can i help?:)",]
    ],
    [
        r"my name is (.*)",
        ["Hello %1, How are you today ?",]
    ],
]