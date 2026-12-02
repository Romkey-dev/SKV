# ЛР № 8. Git Submodules, LFS и Container Registry

- **Студент** — Ляхов Роман Андреевич
- **Группа** — ПИН-б-о-24-2

[Методичка](0802_lab.md) · [Родительский проект SourceCraft](https://sourcecraft.dev/k-r1xter/skv-lab8-parent) · [Проект Git LFS в SourceCraft](https://sourcecraft.dev/k-r1xter/skv-lab8-lfs)

## Submodules

В родительский проект добавил `libs/shared` из `shared-library` и `libs/assets` из `shared-assets`. Добавил функцию сложения в библиотеку, затем выполнил `git submodule update --remote libs/shared` и закоммитил новый указатель. Родительский репозиторий стал ссылаться на `49216d0` вместо `ff207e3`. Третий submodule — публичный учебный репозиторий GitHub. Все зависимости закреплены через записи режима `160000`.

## Git LFS

После переноса в SourceCraft рекурсивный клон родительского коммита `013bf85` подтвердил три закреплённые версии. `libs/shared` — `49216d0`, `libs/assets` — `28e3414`, `libs/external` — `7fd1a60`.

В Debian12 установил Git LFS 3.3.0 и добавил правила для `*.mp3` и `*.mp4`. Использовал синтетические двоичные файлы по 2 МиБ для проверки хранения и передачи. Они предназначены для проверки LFS, а не для воспроизведения. Команды `git show` и `git lfs pointer --check` подтвердили наличие указателей в коммите.

Оба объекта загружены в SourceCraft. В свежем клоне коммита `d5c7ed6` команда `git lfs pull` скачала оба файла, `git lfs fsck` прошла успешно, а `cmp` подтвердил побайтовое совпадение с исходными файлами. Размер каждого файла — 2 097 152 байта.

## Container Registry — теоретическая часть

**Практическое ограничение.** В форме создания Docker Registry SourceCraft потребовал привязать платёжный аккаунт, которого у организации нет. Поэтому создание реестра, сборка и публикация образа в CI, скачивание из второго проекта и проверка запущенного контейнера описаны теоретически. [Dockerfile](registry/Dockerfile) и [приложение](registry/app.py) подготовлены.

1. Создать реестр типа Docker и подключить его к репозиторию, который публикует образ. Для подключения требуется роль администратора организации. [Подключение реестра в SourceCraft](https://sourcecraft.dev/portal/docs/ru/sourcecraft/operations/connect-registry)
2. Передать токен с доступом на запись как секрет CI. На исполнителе с Docker собрать образ из каталога `registry` и опубликовать его с тегом версии. Пример команд для корня каталога ЛР № 8 приведён ниже. [Настройка Docker для SourceCraft](https://sourcecraft.dev/portal/docs/en/sourcecraft/operations/configure-docker)

```bash
APP_VERSION=1.0.0
REGISTRY_ID='<идентификатор-реестра>'
IMAGE="pkg.sourcecraft.tech/cr/k-r1xter/${REGISTRY_ID}/lab8-app:${APP_VERSION}"

printf '%s\n' "$REGISTRY_TOKEN" | docker login pkg.sourcecraft.tech --username iam --password-stdin
docker build --tag "$IMAGE" registry/
docker push "$IMAGE"
```

3. Во втором проекте выполнить вход в тот же реестр с доступом на чтение и скачать образ по тому же адресу. Для воспроизводимого развёртывания можно закрепить digest, полученный при публикации.

```bash
docker pull "$IMAGE"
docker run --detach --rm --name lab8-check \
  --env "APP_VERSION=$APP_VERSION" --publish 127.0.0.1:5000:5000 "$IMAGE"
curl --fail http://127.0.0.1:5000/health
docker stop lab8-check
```

В задаче CI проверка `/health` должна дождаться запуска контейнера и подтвердить ответ HTTP 200 с JSON `{"status":"ok","version":"1.0.0"}`. Значение `APP_VERSION` передаётся при запуске контейнера, а тег образа используется для выбора версии в реестре.

## Кратко о механике

- Submodule фиксирует коммит отдельного репозитория. Subtree хранит файлы зависимости в истории основного проекта.
- `git submodule update --init --recursive` загружает закреплённые версии. `--remote` берёт актуальный коммит отслеживаемой ветки.
- LFS хранит в Git указатель с хешем и размером, а содержимое загружает в отдельное хранилище.
- Container Registry хранит образы. Тег удобен для версии, digest однозначно идентифицирует содержимое.
