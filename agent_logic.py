import random

def generate_content_plan(brand, niche, audience, platforms, goal, tone, days):
    """
    Pure Python rule-based generator.
    No external APIs. Returns a list of dicts.
    """

    if not platforms:
        platforms = ["Instagram"]

    post_ideas = [
        "Behind the scenes of daily work",
        "Customer testimonial highlight",
        "Educational tips related to the niche",
        "Before-and-after transformation story",
        "Meet the team introduction post",
        "Breakdown of key product benefits",
        "Trending topic with brand's point of view",
        "Motivational quote aligned with brand values",
        "Interactive poll or question for audience",
        "Story about brand mission or journey"
    ]

    hashtag_templates = [
        "#marketing #branding #content",
        "#digitalmarketing #socialmedia",
        "#trending #reels #explore",
        f"#{niche.replace(' ', '').lower()} #brand #{brand.replace(' ', '').lower()}",
        "#growth #business #strategy"
    ]

    times = ["Morning 9–11 AM", "Afternoon 1–3 PM", "Evening 6–9 PM"]

    plan = []

    for day in range(1, days + 1):
        for platform in platforms:
            idea = random.choice(post_ideas)
            hashtags = random.choice(hashtag_templates)
            time_slot = random.choice(times)

            caption = (
                f"{idea}. "
                f"This post is crafted in a {tone.lower()} tone to drive {goal.lower()} "
                f"for {brand}. Engage, share, and connect with {audience}!"
            )

            plan.append({
                "day": day,
                "platform": platform,
                "post_idea": idea,
                "caption": caption,
                "hashtags": hashtags,
                "suggested_time": time_slot,
            })

    return plan
