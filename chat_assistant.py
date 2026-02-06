import joblib
from knowledge_base import career_map

print("🤖 AI Career Guidance Assistant")
print("=" * 60)

# load trained model
model = joblib.load("career_model.pkl")

name = input("👤 Name: ")
education = input("📚 Current Education: ")

while True:
    print("\n📝 Describe your interests/hobbies (or type 'exit' to quit): ")
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("👋 Thank you! Good luck with your career!")
        break

    # predict domain
    domain = model.predict([user_input])[0]
    rec = career_map.get(domain, {"careers": [], "courses": [], "skills": []})

    print("\n" + "=" * 60)
    print(f"👤 {name} | 🎓 {education}")
    print(f"🎯 AI Analysis: {domain.upper()}")

    print("\n💼 RECOMMENDED CAREERS:")
    for i, career in enumerate(rec["careers"], start=1):
        print(f"   {i}. {career}")

    print("\n📚 SUGGESTED COURSES:")
    for i, course in enumerate(rec["courses"], start=1):
        print(f"   {i}. {course}")

    print("\n⭐ ESSENTIAL SKILLS:")
    for i, skill in enumerate(rec["skills"], start=1):
        print(f"   {i}. {skill}")

    print("=" * 60)
