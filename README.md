# Laptop Price Prediction CI/CD

Практична робота №4. Організація автоматичної збірки
та тестування ML-застосунку через GitHub Actions,
Gitea та Jenkins.

## Застосунок

Прогнозування вартості ноутбуків за допомогою
Decision Tree Regressor та Flask API.

Використано ML-модель із практичної роботи №3.

## Збірка образу

    docker build -t laptop-price .

## Тестування

    docker run --rm laptop-price python -m pytest -v

## Запуск застосунку

    docker run --rm -p 127.0.0.1:8000:8000 laptop-price

Endpoints:

- GET /health
- POST /predict

## Запуск Gitea та Jenkins

    docker compose up -d --build
    docker ps

Gitea: http://localhost:3000

Jenkins: http://localhost:8080

## CI Pipeline

GitHub Actions та Jenkins виконують:

1. Отримання вихідного коду.
2. Збірку Docker-образу.
3. Запуск автоматичних тестів.

Pipeline запускається автоматично за подією Pull Request.
Для Jenkins використовується webhook Gitea.

## Dataset

https://github.com/alexeygrigorev/datasets/blob/master/laptops.csv