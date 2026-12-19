# Dokku

FastAPI-приложение, которое при пуше в `main` деплоится в Dokku через GitHub Actions на self-hosted runner.

Приложение: http://80.247.199.111

## Пайплайн

1. `test`: pytest на `ubuntu-latest`.
2. `deploy`: на self-hosted runner на VPS, `git push` в Dokku и smoke-тест `/health`.

## Настройка сервера

```bash
dokku apps:create devops-dokku
dokku git:set devops-dokku deploy-branch main
dokku domains:set devops-dokku 80.247.199.111
dokku ports:set devops-dokku http:80:5000

ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519 -N ""
cat ~/.ssh/id_ed25519.pub | sudo dokku ssh-keys:add gh-runner
```
