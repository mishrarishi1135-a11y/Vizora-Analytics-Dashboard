import streamlit as st
import random
import time
st.title("🎲 Real Rolling Dice")


# Dice images (Screenshot se liye gaye exact links)
dice_images = {
    1: "https://upload.wikimedia.org/wikipedia/commons/1/1b/Dice-1-b.svg",
    2: "https://upload.wikimedia.org/wikipedia/commons/5/5f/Dice-2-b.svg",
    3: "https://upload.wikimedia.org/wikipedia/commons/b/b1/Dice-3-b.svg",
    4: "https://upload.wikimedia.org/wikipedia/commons/f/fd/Dice-4-b.svg",
    5: "https://upload.wikimedia.org/wikipedia/commons/0/08/Dice-5-b.svg",
    6: "https://upload.wikimedia.org/wikipedia/commons/2/26/Dice-6-b.svg"
}

# Ek empty placeholder banayein jisme dice image update hogi
dice_placeholder = st.empty()

# Shuruat mein dice 1 dikhane ke liye
dice_placeholder.image(dice_images[1], width=150)

# Roll Dice Button
if st.button("Roll Dice 🎲"):
    # Smooth rolling animation ke liye loop (pehle tez, phir dheere)
    delays = [0.05, 0.05, 0.07, 0.08, 0.1, 0.12, 0.15, 0.2, 0.25, 0.3]
    
    last_roll = 1
    for delay in delays:
        # Har baar naya random number taaki dice ghumta hua lage
        roll = random.choice([i for i in range(1, 7) if i != last_roll])
        last_roll = roll
        dice_placeholder.image(dice_images[roll], width=150)
        time.sleep(delay)
        
    # Final result
    final_number = random.randint(1, 6)
    dice_placeholder.image(dice_images[final_number], width=150)
    st.success(f"You got: {final_number}")