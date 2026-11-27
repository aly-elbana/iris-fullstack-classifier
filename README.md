# Iris Full-Stack Classifier

- **Description:** Extend the FastAPI Iris classifier with a web UI and PostgreSQL inference logging, all runnable with Docker Compose.
- **Inputs:** Sepal length, sepal width, petal length, and petal width in centimetres.
- **Classes:** Setosa, versicolor, and virginica.

## Assignment

- Create a `ui/` directory with a Streamlit app for entering the four measurements.
- Send the measurements from the UI to the API's `POST /predict` endpoint and display the predicted species.
- Add a `ui/Dockerfile` to build and run the Streamlit app.
- Add a root-level `compose.yaml` with services for the API, UI, and PostgreSQL.
- Use the lightweight official PostgreSQL image `postgres:16-alpine` and configure a persistent data volume.
- Create `api/.env` with a `DATABASE_URL` for the Compose PostgreSQL service, for example:
  `DATABASE_URL=postgresql://postgres:postgres@db:5432/iris`
- Keep the database name, user, and password consistent between `api/.env` and the Compose PostgreSQL settings.
- Configure the UI to call the API at `http://api:8000` from inside Compose; use the Compose service name, not `localhost`.
- Start the full stack from the project root with `docker compose up --build`.
- Verify the UI prediction, API docs at `http://localhost:8000/docs`, and inference records in PostgreSQL.
<<<<<<< HEAD

## Project structure

```
.
├── compose.yaml          # db (postgres:16-alpine) + api (FastAPI) + ui (Streamlit)
├── api/
│   ├── .env              # DATABASE_URL=postgresql://postgres:postgres@db:5432/iris
│   ├── Dockerfile
│   ├── main.py
│   ├── requirements.txt
│   └── model/iris_model.pkl
├── ui/
│   ├── Dockerfile
│   ├── app.py            # Streamlit form -> POST http://api:8000/predict
│   └── requirements.txt
└── notebooks/Iris_model.ipynb
```

## Run the full stack

From the project root:

```bash
docker compose up --build
```

Compose starts PostgreSQL first, waits for its healthcheck, then starts the
API, and starts the UI once the API is healthy.

| Service | URL |
|---|---|
| Streamlit UI | <http://localhost:8501> |
| API docs (Swagger) | <http://localhost:8000/docs> |

The database name, user and password are `iris` / `postgres` / `postgres`.
They are set in `compose.yaml` (`db` service) and in `api/.env`.
If you change one, change the other as well. Data is stored in the named
volume `pgdata`, so it survives `docker compose down`. Use
`docker compose down -v` to wipe it.

## Verify

1. **UI prediction:** open <http://localhost:8501>, enter the four
   measurements (e.g. 5.1, 3.5, 1.4, 0.2) and click **Predict species**.
   The result should be *Iris setosa*.
2. **API docs:** open <http://localhost:8000/docs> and try `POST /predict`
   with `{"feature_array": [5.1, 3.5, 1.4, 0.2]}`.
3. **Inference records in PostgreSQL:**

   ```bash
   docker compose exec db psql -U postgres -d iris \
     -c "SELECT id, features, prediction, created_at FROM inferences ORDER BY id DESC LIMIT 10;"
   ```

   You should see one row per prediction made from the UI or the API.

Stop everything with `docker compose down`.
=======
>>>>>>> e0c0dc87231f32d990886af3e4fd26f7cbfac8bc
