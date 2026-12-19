# Dokku

FastAPI-приложение, которое при пуше в `main` деплоится в Dokku через GitHub Actions на self-hosted runner.

Приложение: http://80.247.199.111

## Пайплайн

1. `test`: pytest на `ubuntu-latest`.
2. `security`: проверки безопасности, см. ниже.
3. `deploy`: только если `test` и `security` прошли. На self-hosted runner на VPS, `git push` в Dokku и smoke-тест `/health`.

## SecOps

- **Gitleaks**: секреты в коде и во всей истории git.
- **Trivy** (`fs`): ошибки конфигурации Dockerfile и секреты в файлах.
- **Trivy** (`image`): уязвимости HIGH/CRITICAL в собранном образе.

Что проверки поймали:
- Trivy нашёл 11 HIGH-уязвимостей в пакетах базового образа `python:3.12-slim`, деплой был заблокирован. Исправлено обновлением пакетов в Dockerfile.
- Gitleaks нашёл API-ключ в [PR #1](https://github.com/lalefrutto/devops-dokku/pull/1), PR закрыт без слияния.

## Настройка сервера

```bash
dokku apps:create devops-dokku
dokku git:set devops-dokku deploy-branch main
dokku domains:set devops-dokku 80.247.199.111
dokku ports:set devops-dokku http:80:5000

ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519 -N ""
cat ~/.ssh/id_ed25519.pub | sudo dokku ssh-keys:add gh-runner
```
