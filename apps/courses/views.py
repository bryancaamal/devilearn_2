from django.shortcuts import render

# Create your views here.

def course_list(request):
    courses = [
        {
            'id': 1,
            'level': 'Principiante',
            'rating': 4.8,
            'course_title':'Python: fundamentos hasta los detalles',
            'instructor':'Alison Walsh',
            'course_image':'images/curso_1.jpg',
            'instructor_image':'https://randomuser.me/api/portraits/women/68.jpg',
        },
        {
            'id': 2,
            'level': 'Principiante',
            'rating': 4.2,
            'course_title':'Guia para principiantes sobre gestion empresarial exitosa: Negocios y mas',
            'instructor':'Patty Kutch',
            'course_image':'images/curso_2.jpg',
            'instructor_image':'https://randomuser.me/api/portraits/women/20.jpg',
        },
        {
            'id': 3,
            'level': 'Principiante',
            'rating': 4.6,
            'course_title':'Una fascinante teoria de la probabilidad. Practica. Aplicacion. Como super',
            'instructor':'Alonso Murray',
            'course_image':'images/curso_3.jpg',
            'instructor_image':'https://randomuser.me/api/portraits/men/32.jpg',
        },
        {
            'id': 4,
            'level': 'Principiante',
            'rating': 5.0,
            'course_title':'Introduccion: Aprendizaje Automatico y LLM. Implementacion en Software Modeno',
            'instructor':'Gregoery Harris',
            'course_image':'images/curso_4.jpg',
            'instructor_image':'https://randomuser.me/api/portraits/men/45.jpg',
        }
    ]
    return render(request, 'cursos/courses.html', {
        'courses': courses
    })

def course_detail(request):
    course = {
        "course_title": "Django Aplicaciones",
        "course_link":"",
        "info_course": {
            "lessons": 79,
            "duration": "8",
            "instructor": "Ricardo Cuéllar"
        },
        "course_content": [
            {
            "id": 1,
            "name": "Introduccion al curso",
            "Lessons": 
                [
                    {
                        "name": "Bienvenida al curso",
                        "type": "video",
                    },
                    {
                        "name": "¿Que es Django?",
                        "type": "article",
                    } 
                ]            
            },
            {
                "name": "Que aprenderás en el curso?",
                "type": "video",
            },
            {
                "name": "¿como usar la plataforma?",
                "type": "article",
            } 
        ]            
    }               
    return render(request, 'cursos/course_detail.html', {
        'course': course})

def course_lessons(request):
    pass
