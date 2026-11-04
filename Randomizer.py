import random

def generate_metadata_template(topic, answer_hint):
    # Hook variations
    hooks = [
        "Dimagi Kasrat! 🧠", 
        "Dum hai toh batao! 🤯", 
        "Challenge for sharp minds! 🔥", 
        "Kya aap iska jawab jante hain? 🧐", 
        "Smart log hi uttar de payenge! 💡"
    ]
    
    # Description intros
    intros = [
        f"Aaj ki paheli: {topic}. Dhyan se sunein aur samjhein.",
        f"Ek aisi paheli jo aapka dimag ghuma degi: {topic}.",
        f"Dekhte hain kitne log iska sahi logic pakad paate hain! Vishay: {topic}."
    ]
    
    # Call-to-Action variations
    ctas = [
        "Apna uttar comment box me likhiye!",
        "Agar uttar pata hai toh turant comment karein!",
        "Pause kijiye aur soch kar jawab bataiye."
    ]
    
    # Hashtags bank
    hashtag_pool = ["#shorts", "#paheli", "#hindiquiz", "#brainteaser", "#mindgames", "#quizshorts", "#facts"]
    
    # Title banayein
    title = f"{random.choice(hooks)} | {topic} #shorts"
    
    # Description banayein
    selected_tags = " ".join(random.sample(hashtag_pool, 4))
    description = (
        f"{random.choice(intros)}\n\n"
        f"💡 Hint: {answer_hint}\n"
        f"👉 {random.choice(ctas)}\n\n"
        f"{selected_tags}"
    )
    
    # Tags array (5-7 unique tags)
    base_tags = ["hindi paheli", "dimagi paheliyan", "quiz shorts", "gk questions"]
    specific_tags = [f"{topic} paheli", f"{topic} quiz"]
    tags = list(set(base_tags + specific_tags))
    
    return {
        "title": title,
        "description": description,
        "tags": tags
    }

# Example use:
data = generate_metadata_template("Katori me katori", "Ye gol hoti hai")
print("TITLE:\n", data["title"])
print("\nDESCRIPTION:\n", data["description"])
print("\nTAGS:\n", data["tags"])
