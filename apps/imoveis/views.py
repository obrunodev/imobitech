from django.shortcuts import render
from django.http import HttpRequest


def lista_imoveis(request: HttpRequest):
    """View for property listing (mock data for demo)"""
    
    # Mock data for demonstration
    imoveis_mock = [
        {
            "id": 1,
            "titulo": "Modern Apartment Downtown",
            "tipo": "apartment",
            "preco": 350000,
            "quartos": 2,
            "banheiros": 1,
            "area": 65,
            "bairro": "Downtown",
            "cidade": "São Paulo",
            "descricao": "Modern and well-located apartment, close to commerce and public transportation.",
            "imagem": "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=400&h=300&fit=crop"
        },
        {
            "id": 2,
            "titulo": "Spacious House with Garden",
            "tipo": "house",
            "preco": 580000,
            "quartos": 3,
            "banheiros": 2,
            "area": 120,
            "bairro": "Jardins",
            "cidade": "São Paulo",
            "descricao": "Beautiful house with garden, garage for 2 cars and complete leisure area.",
            "imagem": "https://images.unsplash.com/photo-1570129477492-45c003edd2be?w=400&h=300&fit=crop"
        },
        {
            "id": 3,
            "titulo": "Cozy and Compact Studio",
            "tipo": "studio",
            "preco": 220000,
            "quartos": 1,
            "banheiros": 1,
            "area": 35,
            "bairro": "Vila Madalena",
            "cidade": "São Paulo",
            "descricao": "Perfect studio for singles or couples, in a bohemian and vibrant neighborhood.",
            "imagem": "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=400&h=300&fit=crop"
        },
        {
            "id": 4,
            "titulo": "Luxury Penthouse with Pool",
            "tipo": "penthouse",
            "preco": 1200000,
            "quartos": 4,
            "banheiros": 3,
            "area": 200,
            "bairro": "Morumbi",
            "cidade": "São Paulo",
            "descricao": "Exclusive penthouse with private pool, panoramic view and high-end finishing.",
            "imagem": "https://images.unsplash.com/photo-1580587771525-78b9dba3b914?w=400&h=300&fit=crop"
        },
        {
            "id": 5,
            "titulo": "Economic Kitnet",
            "tipo": "kitnet",
            "preco": 150000,
            "quartos": 1,
            "banheiros": 1,
            "area": 25,
            "bairro": "Brás",
            "cidade": "São Paulo",
            "descricao": "Compact and economic kitnet, ideal for investment or first property.",
            "imagem": "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=400&h=300&fit=crop"
        },
        {
            "id": 6,
            "titulo": "Two-Story House",
            "tipo": "two-story",
            "preco": 750000,
            "quartos": 4,
            "banheiros": 3,
            "area": 180,
            "bairro": "Moema",
            "cidade": "São Paulo",
            "descricao": "Spacious two-story house with living room in two environments, planned kitchen and backyard.",
            "imagem": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=400&h=300&fit=crop"
        }
    ]
    
    context = {
        "imoveis": imoveis_mock,
        "total_imoveis": len(imoveis_mock),
    }
    
    return render(request, "imoveis/lista.html", context)
