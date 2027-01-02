-- Sendero: cuentas, sesiones, códigos de ingreso y los datos de cada persona.
-- Se aplica al arrancar el servidor; cada sentencia se puede repetir sin efecto.

create table if not exists users (
  id          bigint generated always as identity primary key,
  email       text not null unique,
  created_at  timestamptz not null default now(),
  last_login  timestamptz
);
-- la versión de los términos y de la política de privacidad que la persona aceptó, y cuándo
-- (al aceptarlos también consiente que sus datos se guarden en servidores de los Estados Unidos)
alter table users add column if not exists legal_version int;
alter table users add column if not exists legal_at timestamptz;
-- la contraseña, como s1$sal$hash (scrypt); vacía en las cuentas viejas que entraban solo con un código por correo
alter table users add column if not exists pw text;
-- la cuenta de Google unida (su identificador, sub), si la persona entró con Google
alter table users add column if not exists google_sub text;
create unique index if not exists users_google_sub on users (google_sub) where google_sub is not null;
-- cuándo la persona demostró que el correo es suyo (con un código por correo o entrando con Google).
-- Una cuenta creada con contraseña y sin código no lo demostró: si después alguien entra con Google con ese correo,
-- la contraseña deja de valer, así nadie puede crear una cuenta con el correo de otra persona y quedarse adentro
alter table users add column if not exists verified_at timestamptz;

-- una fila por dispositivo con la sesión iniciada; se guarda el hash del token, nunca el token
create table if not exists sessions (
  token_hash  bytea primary key,
  user_id     bigint not null references users(id) on delete cascade,
  created_at  timestamptz not null default now(),
  last_seen   timestamptz not null default now(),
  expires_at  timestamptz not null,
  device      text not null default ''
);
create index if not exists sessions_user on sessions (user_id);
create index if not exists sessions_expires on sessions (expires_at);

-- el último código pedido por cada correo, con su hash y los intentos
create table if not exists login_codes (
  email         text primary key,
  code_hash     bytea not null,
  expires_at    timestamptz not null,
  attempts      int not null default 0,
  sent_at       timestamptz not null default now(),
  sends         int not null default 1,
  window_start  timestamptz not null default now()
);

-- los datos de la app, clave por clave, como los guarda el teléfono o el navegador.
-- at: la hora de la escritura en el dispositivo (gana la más reciente);
-- rev: un número que crece con cada cambio, para pedir solo lo nuevo;
-- deleted: la clave se borró y los otros dispositivos tienen que borrarla también.
create sequence if not exists kv_rev;
create table if not exists kv (
  user_id   bigint not null references users(id) on delete cascade,
  k         text not null,
  v         jsonb,
  at        bigint not null,
  rev       bigint not null,
  size      int not null default 0,
  deleted   boolean not null default false,
  primary key (user_id, k)
);
create index if not exists kv_user_rev on kv (user_id, rev);
