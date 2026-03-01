# =============================================
#   WellFit Bot — Rule Based Chatbot
#   Enhanced with 20+ health & fitness topics
# =============================================

RULES = {
    # ---- GREETINGS ----
    "hello":        "Hey there! 👋 I'm WellFit Bot, your personal health & fitness assistant!\nAsk me about nutrition, workouts, mental health and more!",
    "hi":           "Hey there! 👋 I'm WellFit Bot, your personal health & fitness assistant!\nAsk me about nutrition, workouts, mental health and more!",

    # ---- NUTRITION ----
    "calorie":      "🍽️ Calorie Calculator Guide:\n• Women: ~2000 kcal/day | Men: ~2500 kcal/day (maintenance)\n• To lose weight: eat 300-500 kcal LESS than your maintenance\n• To gain weight: eat 300-500 kcal MORE than your maintenance\n• Use apps like MyFitnessPal to track your daily calories easily!",

    "meal plan":    "🥦 Weekly Meal Plan:\n• Breakfast: Oats / Eggs / Idli with sambar\n• Lunch: Rice + Dal + Vegetables + Salad\n• Dinner: Roti + Sabzi + Curd\n• Veg options: Paneer, Tofu, Lentils, Chickpeas\n• Non-veg options: Chicken, Fish, Eggs, Turkey\n• Tip: Prep your meals on Sunday for the whole week!",

    "snack":        "🍎 Healthy Snack Suggestions:\n• Handful of mixed nuts (almonds, walnuts)\n• Greek yogurt with berries\n• Apple with peanut butter\n• Boiled eggs\n• Hummus with veggies\n• Banana + protein shake\n• Roasted chana or makhana\n• Avoid: chips, cookies, sugary drinks!",

    "macro":        "🧂 Macro Calculator Breakdown:\n• Protein: 1.6-2.2g per kg of body weight\n• Carbohydrates: 45-55% of total calories\n• Fats: 20-35% of total calories\n• Example for 70kg person (2000 kcal):\n  → Protein: ~140g (560 kcal)\n  → Carbs: ~225g (900 kcal)\n  → Fats: ~60g (540 kcal)",

    "iron":         "🩸 Iron & Vitamin Deficiency Tips:\n• Iron-rich foods: spinach, lentils, red meat, tofu, pumpkin seeds\n• Vitamin D: sunlight (15-20 min/day), eggs, fatty fish\n• Vitamin B12: eggs, dairy, meat, fortified cereals\n• Vitamin C: oranges, lemon, bell peppers (helps absorb iron!)\n• Get a blood test every 6 months to check levels!",

    "vitamin":      "🩸 Vitamin Tips:\n• Vitamin D: sunlight daily + eggs + fatty fish\n• Vitamin C: citrus fruits, bell peppers, broccoli\n• Vitamin B12: dairy, eggs, meat, fortified foods\n• Folate: leafy greens, beans, lentils\n• Tip: A balanced colorful diet covers most vitamins!",

    "fasting":      "🕒 Intermittent Fasting Guide:\n• 16:8 method: Fast for 16 hours, eat in an 8-hour window\n  (e.g., eat from 12pm to 8pm)\n• 5:2 method: Eat normally 5 days, restrict to 500 kcal on 2 days\n• Benefits: fat loss, improved insulin sensitivity, mental clarity\n• During fasting: water, black coffee, green tea are allowed\n• Break fast with: fruits, eggs, light meals — avoid heavy junk!",

    "protein":      "💪 Protein Guide:\n• Eat 1.6-2.2g of protein per kg of body weight daily\n• Best sources: eggs, chicken, fish, paneer, lentils, tofu, Greek yogurt\n• Spread intake across 3-5 meals for best absorption\n• Post-workout: have protein within 30-60 minutes!",

    "water":        "💧 Hydration Guide:\n• Drink 2.5 to 3.5 litres of water daily\n• Add 500ml per hour of exercise\n• Signs of dehydration: fatigue, dark urine, headaches\n• Tip: Drink a glass of water first thing every morning!",

    "hydration":    "💧 Stay Hydrated!\n• Minimum 8 glasses (2 litres) per day\n• More if you exercise or live in a hot climate\n• Herbal teas and coconut water count too!\n• Avoid sugary drinks — they dehydrate you!",

    # ---- FITNESS ----
    "weekly workout": "📅 Weekly Workout Plan:\n• Monday: Chest & Triceps\n• Tuesday: Back & Biceps\n• Wednesday: Legs & Glutes\n• Thursday: Shoulders & Core\n• Friday: Full Body / HIIT\n• Saturday: Cardio / Yoga\n• Sunday: Rest & Recovery\n• Tip: Consistency over intensity — show up every week!",

    "home workout": "🏠 Home Workout Routine (No Equipment):\n• Warm up: 5 min jumping jacks + arm circles\n• Push-ups: 3 sets x 15 reps\n• Squats: 3 sets x 20 reps\n• Lunges: 3 sets x 12 reps each leg\n• Plank: 3 sets x 30-60 seconds\n• Mountain climbers: 3 sets x 20 reps\n• Cool down: 5 min stretching\n• Total time: ~35-40 minutes!",

    "beginner":     "🏋️ Beginner Workout Plan (3 days/week):\n• Day 1 - Full Body: Squats, Push-ups, Rows\n• Day 2 - Rest or light walk\n• Day 3 - Full Body: Lunges, Shoulder press, Plank\n• Day 4 - Rest\n• Day 5 - Full Body: Deadlifts, Bench press, Core\n• Focus on FORM before increasing weight!\n• Rest 60-90 seconds between sets.",

    "intermediate": "🏋️ Intermediate Workout Plan (4 days/week):\n• Day 1 - Push: Bench press, Shoulder press, Triceps\n• Day 2 - Pull: Deadlifts, Rows, Bicep curls\n• Day 3 - Rest\n• Day 4 - Legs: Squats, Leg press, Calf raises\n• Day 5 - Upper Body + Core\n• Add progressive overload every 2 weeks!",

    "advanced":     "🏋️ Advanced Workout Plan (5-6 days/week):\n• Monday: Chest | Tuesday: Back | Wednesday: Legs\n• Thursday: Shoulders | Friday: Arms | Saturday: HIIT\n• Use periodization: vary volume and intensity monthly\n• Track every session — progressive overload is key!\n• Prioritize sleep and nutrition for recovery.",

    "stretch":      "🧘 Stretching & Flexibility Guide:\n• Always stretch AFTER workouts (not before!)\n• Hold each stretch for 20-30 seconds\n• Key stretches: hamstring, quad, hip flexor, shoulder, chest\n• Do yoga or full flexibility sessions 2x per week\n• Benefits: reduces injury, improves posture, relieves soreness!",

    "cardio":       "🫀 Cardio Recommendations:\n• Aim for 150 min/week of moderate cardio\n• Options: brisk walking, running, cycling, swimming, jump rope\n• HIIT burns more fat in less time (20 min = 45 min steady cardio)\n• Best time: morning on empty stomach for fat burning\n• Don't overdo it — 3-4 sessions/week is enough!",

    "workout":      "💪 General Workout Tips:\n• Train each muscle group 2x per week\n• Always warm up for 5-10 minutes before lifting\n• Rest 48 hours before training the same muscle again\n• Stay hydrated during workouts\n• Track your progress every week!",

    # ---- MENTAL HEALTH ----
    "stress":       "😌 Stress Management Tips:\n• Exercise for 20-30 min daily — it releases endorphins!\n• Practice deep breathing: inhale 4 sec, hold 4 sec, exhale 6 sec\n• Limit caffeine and alcohol\n• Talk to a friend or journal your thoughts\n• Take breaks — short walks help reset your mind\n• Sleep 7-9 hours — poor sleep worsens stress!",

    "meditation":   "🧘 Meditation Guide:\n• Start with just 5-10 minutes daily\n• Find a quiet spot, sit comfortably, close your eyes\n• Focus on your breath — in and out\n• When your mind wanders, gently bring it back\n• Apps to try: Headspace, Calm, Insight Timer\n• Benefits: reduces anxiety, improves focus, better sleep!\n• Try to meditate at the same time every day.",

    "motivation":   "💭 Daily Motivation:\n• 'The only bad workout is the one that didn't happen.'\n• 'Take care of your body. It's the only place you have to live.'\n• 'Success is the sum of small efforts repeated day in and day out.'\n• 'You don't have to be great to start, but you have to start to be great.'\n• Remember: Progress, not perfection! 💪",

    "habit":        "📓 Habit Tracker Tips:\n• Start with just 1-2 new habits at a time\n• Use the 21-day rule — it takes 21 days to form a habit\n• Track daily: water intake, workouts, sleep, meals\n• Use apps like Habitica, Streaks, or a simple notebook\n• Reward yourself for hitting weekly goals!\n• Chain habits: e.g., after morning coffee → 10 min walk",

    "morning routine": "🌅 Morning Routine Planner:\n• 6:00 AM - Wake up, drink a glass of water\n• 6:10 AM - 5 min stretching or light yoga\n• 6:20 AM - Exercise (30-45 min workout or walk)\n• 7:10 AM - Shower & freshen up\n• 7:30 AM - Healthy breakfast (eggs / oats / fruits)\n• 8:00 AM - 10 min meditation or journaling\n• 8:15 AM - Plan your top 3 goals for the day\n• Tip: Prepare everything the night before!",

    # ---- GENERAL ----
    "sleep":        "😴 Sleep Guide:\n• Adults need 7-9 hours of quality sleep per night\n• Sleep is when muscles grow and repair!\n• Tips for better sleep:\n  → Keep a consistent schedule (same time every day)\n  → Avoid screens 1 hour before bed\n  → Keep your room cool and dark\n  → Avoid caffeine after 3 PM",

    "lose weight":  "🔥 Weight Loss Guide:\n• Maintain a caloric deficit of 300-500 kcal/day\n• Focus on whole foods: vegetables, lean protein, whole grains\n• Do cardio 3-5x/week + strength training 2-3x/week\n• Drink plenty of water — often hunger is just thirst!\n• Aim for 0.5-1 kg loss per week for sustainable results",

    "weight loss":  "🔥 Weight Loss Guide:\n• Maintain a caloric deficit of 300-500 kcal/day\n• Focus on whole foods: vegetables, lean protein, whole grains\n• Do cardio 3-5x/week + strength training 2-3x/week\n• Drink plenty of water — often hunger is just thirst!\n• Aim for 0.5-1 kg loss per week for sustainable results",

    "bmi":          "📊 BMI Calculator:\n• Formula: BMI = weight(kg) ÷ height(m)²\n• Example: 70kg ÷ (1.75 × 1.75) = BMI of 22.9\n• Underweight: below 18.5\n• Normal: 18.5 - 24.9 ✅\n• Overweight: 25 - 29.9\n• Obese: 30 and above\n• Note: BMI doesn't account for muscle mass!",

    "muscle":       "💪 Muscle Building Guide:\n• Train each muscle group 2x per week\n• Eat in a slight calorie surplus (+200-300 kcal)\n• Consume 1.6-2.2g protein per kg body weight\n• Focus on compound lifts: squats, deadlifts, bench press\n• Sleep 7-9 hours — muscles grow during rest!",

    "bye":          "Goodbye! Stay fit, stay healthy and keep pushing! 💪🌿"
}


def get_response(user_input):
    """
    Search through RULES dictionary and return matching response.
    Converts input to lowercase for case-insensitive matching.
    """
    user_input = user_input.lower()

    for keyword in RULES:
        if keyword in user_input:
            return RULES[keyword]

    return "🤔 Hmm, I don't know that yet!\nTry asking about:\n• Calories, Meal Plan, Macros, Snacks\n• Home Workout, Weekly Plan, Beginner/Advanced\n• Meditation, Stress, Motivation, Morning Routine\n• Sleep, BMI, Protein, Water, Cardio"


# ---- Main chat loop (for terminal testing) ----
if __name__ == "__main__":
    print("=" * 50)
    print("   Welcome to WellFit Bot 🌿")
    print("   Your Health & Fitness Assistant")
    print("=" * 50)
    print("(Type 'bye' to exit)\n")

    while True:
        user = input("You: ")
        if user.strip() == "":
            continue
        reply = get_response(user)
        print("WellFit Bot:", reply)
        print()
        if "bye" in user.lower():
            break