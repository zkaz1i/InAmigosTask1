
from flask import Flask, render_template

app = Flask(__name__)

PROJECTS = {
    
"udaan": {
    "name": "Project Udaan",
    "image": "udaan/udaanb.jpg",
    "category": "Women Empowerment",
    "tagline": "Creating opportunities. Building independence.",

    "description": (
        "Project Udaan is an initiative by Inamigos Foundation "
        "focused on empowering girls and women through education, "
        "skill development, awareness and opportunities for "
        "greater financial independence."
    ),

    "about": (
        "Empowerment is not simply about providing opportunities. "
        "It is also about ensuring that women have the knowledge, "
        "skills and confidence to make independent choices. "
        "Project Udaan works towards this by supporting women "
        "through skill-building activities, awareness programmes "
        "and collaborations with Self-Help Groups, particularly "
        "in rural communities."
    ),

    "why_it_matters": (
        "Limited access to education, professional skills, "
        "financial resources and awareness can restrict women's "
        "opportunities. Udaan aims to address these challenges "
        "by encouraging learning, self-reliance and participation "
        "in economic and community life."
    ),

    "focus": [
        "Skill development and vocational learning",
        "Digital literacy and computer education",
        "Financial independence and entrepreneurship",
        "Women's rights and personal awareness",
        "Menstrual hygiene awareness",
        "Confidence and communication skills",
        "Support through Self-Help Groups"
    ],

    "activities": [
        {
            "title": "Digital Literacy",
            "description": (
                "Encouraging access to digital knowledge and "
                "computer-based learning, including practical "
                "training in tools such as MS Excel."
            )
        },
        {
            "title": "Skill Development",
            "description": (
                "Promoting practical skills that can help women "
                "explore employment, vocational opportunities "
                "and independent income generation."
            )
        },
        {
            "title": "Women's Awareness",
            "description": (
                "Conducting awareness initiatives around women's "
                "rights, health and menstrual hygiene."
            )
        },
        {
            "title": "Community Support",
            "description": (
                "Working with Self-Help Groups to encourage "
                "collective participation, learning and "
                "financial independence."
            )
        }
    ],

    "impact": "900+",
    "impact_label": "Women empowered",
    "impact_source": "Inamigos Foundation's official Udaan article"
},

    
"prakriti": {
    "name": "Project Prakriti",
    "image": "prakriti/prakritib.jpg",
    "category": "Environment & Sustainability",
    "tagline": "Planting change. Protecting our planet.",

    "description": (
        "Project Prakriti is an environmental initiative by "
        "Inamigos Foundation that promotes sustainability, "
        "environmental awareness and responsible use of natural "
        "resources. Through plantation drives and awareness "
        "activities, the initiative encourages individuals and "
        "communities to adopt environmentally conscious practices."
    ),

    "about": (
        "Environmental protection requires more than occasional "
        "action. It involves building everyday habits that reduce "
        "waste, conserve natural resources and protect the "
        "environment for future generations. Project Prakriti "
        "works towards this goal by promoting tree plantation, "
        "sustainable living and awareness of environmental issues. "
        "The Foundation also highlights the importance of "
        "eco-friendly agricultural practices and community "
        "participation in conservation efforts."
    ),

    "why_it_matters": (
        "Deforestation, pollution, excessive waste and the "
        "unsustainable use of natural resources place increasing "
        "pressure on the environment. Water and energy conservation, "
        "responsible consumption and greater green cover are "
        "important steps towards addressing these challenges. "
        "Prakriti aims to encourage environmental responsibility "
        "through awareness and community-led initiatives."
    ),

    "focus": [
        "Tree plantation and increasing green cover",
        "Environmental awareness and conservation",
        "Water conservation and responsible usage",
        "Energy conservation",
        "Waste reduction and responsible disposal",
        "Reducing single-use plastic",
        "Sustainable living and consumption",
        "Eco-friendly agricultural practices"
    ],

    "activities": [
        {
            "title": "Tree Plantation Drives",
            "description": (
                "Organising plantation initiatives to encourage "
                "green cover and spread awareness about the "
                "importance of trees and environmental protection."
            )
        },
        {
            "title": "Water Conservation",
            "description": (
                "Promoting responsible water usage and spreading "
                "awareness about water conservation through "
                "everyday practices and community engagement."
            )
        },
        {
            "title": "Sustainable Living",
            "description": (
                "Encouraging environmentally conscious habits "
                "through the Lifestyle for Environment (LIFE) "
                "approach, including mindful consumption and "
                "resource conservation."
            )
        },
        {
            "title": "Waste Management",
            "description": (
                "Promoting waste segregation, recycling, reuse "
                "and the reduction of unnecessary waste to "
                "encourage cleaner surroundings."
            )
        },
        {
            "title": "Plastic Reduction",
            "description": (
                "Raising awareness about the environmental impact "
                "of single-use plastics and encouraging reusable "
                "alternatives."
            )
        },
        {
            "title": "Eco-friendly Agriculture",
            "description": (
                "Supporting awareness of environmentally "
                "responsible agricultural practices and "
                "sustainable approaches to food production."
            )
        }
    ],

    "impact": "20,000+",
    "impact_label": "Saplings planted",
    "impact_source": "Inamigos Foundation's official About Us page"
},


    
"seva": {
    "name": "Project Seva",
    "image": "seva/sevab.jpg",
    "category": "Food & Community Support",
    "tagline": "Serving humanity. Restoring dignity.",

    "description": (
        "Project Seva is a community-support initiative by "
        "Inamigos Foundation focused on providing food, clothing "
        "and essential supplies to individuals and families "
        "facing economic hardship. Through distribution drives "
        "and volunteer-led outreach, the initiative aims to "
        "address immediate needs while promoting dignity and "
        "compassion within communities."
    ),

    "about": (
        "Access to nutritious food, suitable clothing and basic "
        "essentials is fundamental to a person's well-being. "
        "However, many individuals and families continue to "
        "experience difficulties meeting these everyday needs. "
        "Project Seva works to support underserved communities "
        "through food and clothing distribution, seasonal relief "
        "efforts and community outreach. Its activities reflect "
        "the importance of extending practical support to people "
        "who need it, regardless of their circumstances."
    ),

    "why_it_matters": (
        "Food insecurity and limited access to essential clothing "
        "can affect health, comfort and everyday well-being. "
        "These challenges can become particularly difficult "
        "during extreme weather conditions and periods of "
        "financial hardship. Project Seva aims to respond to "
        "such needs through community participation, volunteer "
        "efforts and the distribution of essential supplies."
    ),

    "focus": [
        "Food distribution and hunger relief",
        "Clothing and essential supplies",
        "Winter relief and seasonal support",
        "Community outreach and assistance",
        "Support for elderly individuals",
        "Inclusive support for underserved communities",
        "Volunteer-led distribution initiatives"
    ],

    "activities": [
        {
            "title": "Food Distribution",
            "description": (
                "Organising food distribution initiatives to "
                "support individuals and families experiencing "
                "food insecurity and limited access to regular meals."
            )
        },
        {
            "title": "Clothing Distribution",
            "description": (
                "Collecting and distributing clothing to people "
                "in need, helping provide everyday essentials "
                "and suitable clothing for different seasons."
            )
        },
        {
            "title": "Winter Relief",
            "description": (
                "Conducting seasonal support drives that include "
                "warm clothing and other winter essentials for "
                "individuals facing difficult living conditions."
            )
        },
        {
            "title": "Community Outreach",
            "description": (
                "Reaching underserved communities through "
                "distribution drives and direct volunteer "
                "engagement to identify and respond to "
                "everyday needs."
            )
        },
        {
            "title": "Support for Elderly Individuals",
            "description": (
                "Extending assistance to elderly members of "
                "communities through the distribution of food, "
                "clothing and other essential supplies."
            )
        },
        {
            "title": "Inclusive Community Support",
            "description": (
                "Supporting underserved and marginalised "
                "communities through outreach initiatives that "
                "promote dignity, inclusion and equal consideration."
            )
        }
    ],

    "impact": "50,000+",
    "impact_label": "Meals and clothing items distributed",
    "impact_source": "Inamigos Foundation's official About Us page"
},


    
"vikas": {
    "name": "Project Vikas",
    "image": "vikas/vikasb.jpg",
    "category": "Youth Development & Skill Building",
    "tagline": "Building skills. Creating opportunities.",

    "description": (
        "Project Vikas is a youth-development initiative by "
        "Inamigos Foundation focused on improving employability "
        "through skill development, practical learning and "
        "internship opportunities. The initiative aims to help "
        "young individuals gain professional exposure, develop "
        "workplace skills and prepare for future career opportunities."
    ),

    "about": (
        "Academic knowledge is important, but entering the "
        "professional world also requires practical skills, "
        "experience and an understanding of workplace expectations. "
        "Project Vikas addresses this gap by providing internship "
        "opportunities across different professional fields. "
        "Through exposure to areas such as data operations, finance, "
        "research, content writing, digital marketing and social work, "
        "the initiative encourages young individuals to develop "
        "skills that can support their career journeys."
    ),

    "why_it_matters": (
        "Many young individuals face challenges when transitioning "
        "from education to employment because they have limited "
        "practical experience or exposure to professional environments. "
        "Developing relevant skills and gaining hands-on experience "
        "can help bridge this gap. Vikas aims to make professional "
        "learning opportunities more accessible and encourage "
        "greater career readiness among young people."
    ),

    "focus": [
        "Internship and practical learning opportunities",
        "Professional and workplace skills",
        "Data operations and research exposure",
        "Finance and administrative learning",
        "Content writing and digital marketing",
        "Social work and community engagement",
        "Employability and career readiness"
    ],

    "activities": [
        {
            "title": "Internship Opportunities",
            "description": (
                "Providing internship opportunities that allow "
                "young individuals to gain exposure to professional "
                "tasks and understand workplace responsibilities."
            )
        },
        {
            "title": "Data Operations",
            "description": (
                "Offering exposure to data-related tasks and "
                "operational processes that help develop analytical "
                "and organisational skills."
            )
        },
        {
            "title": "Research and Finance",
            "description": (
                "Encouraging practical learning through exposure "
                "to research activities, financial processes and "
                "related professional responsibilities."
            )
        },
        {
            "title": "Content and Digital Marketing",
            "description": (
                "Providing opportunities to explore content "
                "creation, communication and digital marketing "
                "aspects of professional work."
            )
        },
        {
            "title": "Social Work Exposure",
            "description": (
                "Introducing interns to social initiatives and "
                "community-oriented work, helping them understand "
                "the role of organisations in addressing social needs."
            )
        },
        {
            "title": "Professional Development",
            "description": (
                "Encouraging the development of communication, "
                "teamwork, time management and other transferable "
                "skills useful in professional environments."
            )
        }
    ],

    "impact": "30,000+",
    "impact_label": "Interns trained",
    "impact_source": "Inamigos Foundation's official About Us page"
},


    
"jeev": {
    "name": "Project Jeev",
    "image": "jeev/jeevb.jpg",
    "category": "Animal Welfare",
    "tagline": "Protecting lives. Extending compassion.",

    "description": (
        "Project Jeev is an animal-welfare initiative by "
        "Inamigos Foundation dedicated to the care, protection "
        "and well-being of animals, particularly stray animals. "
        "Through feeding efforts, rescue-related activities and "
        "awareness initiatives, the project promotes compassion "
        "and responsible treatment of animals."
    ),

    "about": (
        "Stray and vulnerable animals often face challenges "
        "such as limited access to food and water, unsafe "
        "surroundings and a lack of proper care. Project Jeev "
        "aims to address animal welfare concerns through "
        "volunteer-led feeding initiatives, protection efforts "
        "and community awareness. By encouraging people to "
        "recognise the needs of animals around them, the "
        "initiative works towards creating a more compassionate "
        "environment for all living beings."
    ),

    "why_it_matters": (
        "Animals living on the streets can be especially "
        "vulnerable to hunger, dehydration, illness and "
        "injuries. Access to basic care and protection can "
        "make an important difference to their well-being. "
        "Project Jeev highlights the responsibility communities "
        "share in treating animals with kindness and supporting "
        "their welfare."
    ),

    "focus": [
        "Feeding stray animals",
        "Animal rescue and protection",
        "Animal welfare and well-being",
        "Access to food and water",
        "Awareness about responsible animal care",
        "Community participation in animal welfare",
        "Compassionate treatment of vulnerable animals"
    ],

    "activities": [
        {
            "title": "Daily Feeding Initiatives",
            "description": (
                "Supporting stray animals through feeding "
                "activities carried out by the Foundation's "
                "volunteer network. The organisation reports "
                "feeding more than 50 animals daily."
            )
        },
        {
            "title": "Rescue and Protection",
            "description": (
                "Promoting the rescue and protection of animals "
                "in vulnerable situations and highlighting the "
                "importance of timely assistance."
            )
        },
        {
            "title": "Animal Welfare Awareness",
            "description": (
                "Encouraging awareness about the needs of stray "
                "animals and promoting responsible, compassionate "
                "behaviour towards them."
            )
        },
        {
            "title": "Community Participation",
            "description": (
                "Encouraging volunteers and community members "
                "to participate in animal welfare efforts and "
                "support the well-being of animals in their "
                "surroundings."
            )
        },
        {
            "title": "Basic Care and Support",
            "description": (
                "Highlighting the importance of food, water, "
                "protection and appropriate care for animals "
                "living in vulnerable conditions."
            )
        }
    ],

    "impact": "50+",
    "impact_label": "Stray animals fed daily",
    "impact_source": "Inamigos Foundation's official About Us page"
},

    
"bachpanshala": {
    "name": "Project Bachpanshala",
    "image": "bachpanshala/bachpanshalab.jpg",
    "category": "Education & Child Development",
    "tagline": "Nurturing young minds. Building brighter futures.",

    "description": (
        "Project Bachpanshala is an educational initiative by "
        "Inamigos Foundation focused on supporting children from "
        "underprivileged backgrounds. Through learning support, "
        "basic digital literacy and life-skills development, "
        "the initiative aims to make educational opportunities "
        "more accessible and encourage children's overall growth."
    ),

    "about": (
        "Education plays an important role in shaping a child's "
        "future, but access to consistent learning opportunities "
        "and educational resources is not equal for every child. "
        "Project Bachpanshala works towards bridging these gaps "
        "by supporting children's school education, introducing "
        "basic digital literacy and encouraging the development "
        "of essential life skills. Through educational activities "
        "and community engagement, the initiative seeks to create "
        "a supportive environment where children can learn, "
        "explore and develop confidence."
    ),

    "why_it_matters": (
        "Limited access to educational resources, learning "
        "support and digital exposure can affect a child's "
        "development and future opportunities. Beyond classroom "
        "learning, children also benefit from communication, "
        "problem-solving and practical life skills. Bachpanshala "
        "aims to address these needs by encouraging inclusive "
        "learning and supporting children's educational journeys."
    ),

    "focus": [
        "Educational support for underprivileged children",
        "Basic digital literacy",
        "School education and learning assistance",
        "Life-skills development",
        "Access to educational materials",
        "Creative and interactive learning",
        "Confidence and communication development"
    ],

    "activities": [
        {
            "title": "Educational Support",
            "description": (
                "Supporting children's learning through "
                "educational activities and assistance that "
                "complement their school education."
            )
        },
        {
            "title": "Digital Literacy",
            "description": (
                "Introducing children to basic digital concepts "
                "and computer literacy to help them become more "
                "familiar with technology."
            )
        },
        {
            "title": "Learning Materials",
            "description": (
                "Supporting educational activities through "
                "the distribution of stationery, school supplies "
                "and other learning essentials."
            )
        },
        {
            "title": "Life-Skills Development",
            "description": (
                "Encouraging essential life skills such as "
                "communication, confidence, cooperation and "
                "problem-solving through engaging activities."
            )
        },
        {
            "title": "Creative Learning",
            "description": (
                "Promoting interactive learning through games, "
                "creative exercises and group activities that "
                "encourage curiosity and participation."
            )
        },
        {
            "title": "Community Learning Outreach",
            "description": (
                "Engaging with children through educational "
                "outreach activities and visits to community "
                "learning spaces, schools and Anganwadi centres."
            )
        }
    ],

    "impact": "2,000+",
    "impact_label": "Children reached",
    "impact_source": "Inamigos Foundation's social media research"
}
}


@app.context_processor
def inject_projects():
    return {"projects": PROJECTS}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/projects/<project_id>")
def project(project_id):
    project_data = PROJECTS.get(project_id)

    if project_data is None:
        return render_template("404.html"), 404

    return render_template(
        "project_detail.html",
        project=project_data,
        project_id=project_id
    )


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)