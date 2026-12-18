-- ==========================================================================
-- Liga Sudoers - Capstone: esquema do armazenamento.
-- Roda uma vez, na primeira subida do banco, ANTES da carga do momento.
--
--   public : as 6 tabelas OLTP da loja (o "sistema transacional" de onde a
--            fonte/ e extraida todo dia). Compativel com o momento da Liga.
--   liga   : o registro do momento carregado (nome + MOMENTO.json).
--
-- O warehouse da equipe (bronze/silver/plataforma_gold) e criado pelo
-- pipeline da entrega; os chamados usam o schema 'chamados'.
-- ==========================================================================

CREATE TABLE public.pessoas (
    id          bigint PRIMARY KEY,
    nome        varchar(255) NOT NULL,
    sexo        varchar(1)   NOT NULL DEFAULT 'M',
    dt_nasc     date         NOT NULL,
    created_at  timestamp DEFAULT now(),
    updated_at  timestamp DEFAULT now()
);

CREATE TABLE public.categorias (
    id          serial PRIMARY KEY,
    descricao   varchar(255) NOT NULL,
    created_at  timestamp DEFAULT now(),
    updated_at  timestamp DEFAULT now()
);

CREATE TABLE public.produtos (
    id            serial PRIMARY KEY,
    id_categoria  integer NOT NULL,
    descricao     varchar(255) NOT NULL,
    valor_unit    numeric(10,2) NOT NULL,
    created_at    timestamp DEFAULT now(),
    updated_at    timestamp DEFAULT now(),
    CONSTRAINT fk_categoria FOREIGN KEY (id_categoria) REFERENCES public.categorias (id)
);

CREATE TABLE public.pedidos (
    id           serial PRIMARY KEY,
    id_pessoa    bigint NOT NULL,
    dt_venda     timestamp NOT NULL,
    valor_total  numeric(10,2) NOT NULL,
    created_at   timestamp DEFAULT now(),
    updated_at   timestamp DEFAULT now(),
    CONSTRAINT fk_pedidos_pessoa FOREIGN KEY (id_pessoa) REFERENCES public.pessoas (id)
);

CREATE TABLE public.itens_pedidos (
    id_pedido    integer NOT NULL,
    id_produto   integer NOT NULL,
    qtde         integer NOT NULL,
    valor_total  numeric(10,2) NOT NULL,
    created_at   timestamp DEFAULT now(),
    updated_at   timestamp DEFAULT now(),
    CONSTRAINT pkey_itens_pedidos PRIMARY KEY (id_pedido, id_produto),
    CONSTRAINT fk_itens_pedido  FOREIGN KEY (id_pedido)  REFERENCES public.pedidos (id),
    CONSTRAINT fk_itens_produto FOREIGN KEY (id_produto) REFERENCES public.produtos (id)
);

CREATE TABLE public.auditoria_pedidos (
    id_pedido    integer PRIMARY KEY,
    dispositivo  varchar(50) NOT NULL,
    geohash      varchar(50) NOT NULL,
    telefone     varchar(20) NOT NULL,
    created_at   timestamp DEFAULT now(),
    updated_at   timestamp DEFAULT now(),
    CONSTRAINT fk_auditoria_pedido FOREIGN KEY (id_pedido) REFERENCES public.pedidos (id)
);

-- Registro do momento carregado (nome + MOMENTO.json).
CREATE SCHEMA IF NOT EXISTS liga;
CREATE TABLE liga.momento (
    momento       text PRIMARY KEY,
    conteudo      jsonb NOT NULL,
    carregado_em  timestamptz NOT NULL DEFAULT now()
);
