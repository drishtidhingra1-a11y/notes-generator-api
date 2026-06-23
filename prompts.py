def generate_prompt(topic,level,length):
    prompt = f"""
             generate me study notes on the given topic {topic}
             student level {level}
             length of the notes {length}
             explain concept in simple language also use bullet points.
             """
    return prompt