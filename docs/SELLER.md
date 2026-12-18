# Seller guide

You publish a catalog, receive requests and send replies.

```
buyer -> ONIX              -> your app
buyer <- ONIX (port 8082)  <- your app
```

## 1. See what you will do

```sh
./ion seller publish        # publish the example catalog
./ion buyer select          # act as a buyer
```

A stand-in seller receives `select` and answers with `on_select`.

## 2. Send each reply yourself

```sh
./ion seller                # lists every step
./ion seller on_status_PACKED
```

## 3. Plug in your app

Run your app in this codespace, listening on `0.0.0.0`.

1. In `settings.env` set `SELLER_APP_URL=http://host.docker.internal:5000/webhook`
   (your port and path), then run `./ion start`.
2. Run `./ion buyer select`. Your app receives `POST <SELLER_APP_URL>/select`.
3. Your app replies `{ "message": { "ack": { "status": "ACK" } } }`.
4. Your app then sends `on_select` to `http://localhost:8082/bpp/caller/on_select`,
   keeping the same `transactionId` and `messageId`.
5. Continue with `./ion buyer init` and `./ion buyer confirm`.

## Your catalog

Your app sends it to `http://localhost:8082/catalog/publish`. The example is in
`postman/`, request `publish_catalog`. Publishing here checks and signs the catalog
and saves it in `.generated/data/beckn/`. It does not list it for real buyers.
