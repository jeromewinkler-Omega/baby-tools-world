
# Containerization

## Table of content

- [Unlock the SSH key in the agent](#unlock-the-ssh-key-in-the-agent)
- [Build the image on the virtual server](#build-the-image-on-the-virtual-server)
- [Stop older container](#stop-old-container-)
- [Superuser & database management](#superuser--database-management)
  - [Interactively create a new superuser](#interactively-create-a-new-superuser)
  - [Display existing users in the database](#display-existing-users-in-the-database)
  - [Change the password of an existing superuser (e.g., Admin)](#change-the-password-of-an-existing-superuser-eg-admin)
- [Container control & monitoring (remote maintenance)](#container-control--monitoring-remote-maintenance)


https://docs.docker.com/reference/cli/docker/context/

All commands are executed locally in **Windows PowerShell** (from the parent project folder `C:\DevSecOps_Projects\Docusaurus-J\BTW`).

---

## Unlock the SSH key in the agent

After every PC restart, the SSH key must be unlocked once for the background service:
```powershell
ssh-add C:\Users\Users\.ssh\v-server_id_ed25519
```
---

## Build the image on the virtual server

```powershell
docker --context V-Server build -t baby-tools-world:local -f baby-tools-world/Dockerfile baby-tools-world
```

---

## Stop old container 

### Productive operation (background mode `-d` with auto-restart)
```powershell
# Remove old container (if present)
docker --context V-Server rm -f baby-tools-world
```

---

## Superuser & database management

### Interactively create a new superuser
```powershell
docker --context V-Server exec -it baby-tools-world python manage.py createsuperuser
```
https://docs.docker.com/reference/cli/docker/container/exec/ 

### Display existing users in the database
```powershell
docker --context V-Server exec baby-tools-world python manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); print([(u.username, u.is_superuser, u.is_active) for u in User.objects.all()])"
```

### Change the password of an existing superuser (e.g., `Admin`)
```powershell
docker --context V-Server exec -it baby-tools-world python manage.py changepassword Admin
```

---

## Container control & monitoring (remote maintenance)
https://docs.docker.com/reference/cli/docker/context/use/

Docker context commands manage Docker daemon contexts:
| Action | Meaning |
| :- | :-|
|docker context create|create a context|
|docker context ls |list contexts|
|docker context show |show the current context|
|docker context use CONTEXT |set the default context|
|docker context inspect|display context details|
|docker context update |update a context|
|docker context rm |remove contexts|
|docker context export / import |export or import contexts|

For a single command, use the global flag: docker --context NAME ps.

| Action | PowerShell-Command |
| :-| :- |
|**stop container** | `docker --context V-Server stop baby-tools-world` |
|**start container after it was stopped** | `docker --context V-Server start baby-tools-world` | 
|**restart container** | `docker --context V-Server restart baby-tools-world` |
|**stop & delete container** | `docker --context V-Server rm -f baby-tools-world` |
|**show logs** | `docker --context V-Server logs baby-tools-world` |
|**watch live Logs** | `docker --context V-Server logs -f baby-tools-world` |
|**Check status of all container** | `docker --context V-Server ps -a` 