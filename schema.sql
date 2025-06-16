--
-- PostgreSQL database dump
--

-- Dumped from database version 17.5
-- Dumped by pg_dump version 17.5

-- Started on 2025-06-13 14:30:05

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'SQL_ASCII';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 222 (class 1259 OID 16447)
-- Name: Borsellino; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."Borsellino" (
    "ID" integer NOT NULL,
    id_utilizz integer,
    saldo numeric
);


ALTER TABLE public."Borsellino" OWNER TO postgres;

--
-- TOC entry 221 (class 1259 OID 16446)
-- Name: Borsellino_ID_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public."Borsellino_ID_seq"
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public."Borsellino_ID_seq" OWNER TO postgres;

--
-- TOC entry 4937 (class 0 OID 0)
-- Dependencies: 221
-- Name: Borsellino_ID_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public."Borsellino_ID_seq" OWNED BY public."Borsellino"."ID";


--
-- TOC entry 218 (class 1259 OID 16403)
-- Name: Gestore; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."Gestore" (
    "ID" integer NOT NULL,
    nome character varying(50),
    cogn character varying(50),
    email character varying(50) NOT NULL,
    rag_soc character varying(50),
    p_iva character varying(20),
    cod_fis character varying(20),
    nick character varying(15),
    ind character varying(60),
    cap character varying(5),
    citta character varying(40),
    passw character varying(40)
);


ALTER TABLE public."Gestore" OWNER TO postgres;

--
-- TOC entry 217 (class 1259 OID 16402)
-- Name: Gestore_ID_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public."Gestore_ID_seq"
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public."Gestore_ID_seq" OWNER TO postgres;

--
-- TOC entry 4938 (class 0 OID 0)
-- Dependencies: 217
-- Name: Gestore_ID_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public."Gestore_ID_seq" OWNED BY public."Gestore"."ID";


--
-- TOC entry 224 (class 1259 OID 16461)
-- Name: Parcheggio; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."Parcheggio" (
    "ID" integer NOT NULL,
    ind character varying(60),
    cap character varying(5),
    citta character varying(50),
    num_posti integer,
    par_coperto boolean,
    foto text,
    tariffa numeric,
    id_gestore integer,
    tip_auto character varying(20)
);


ALTER TABLE public."Parcheggio" OWNER TO postgres;

--
-- TOC entry 223 (class 1259 OID 16460)
-- Name: Parcheggio_ID_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public."Parcheggio_ID_seq"
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public."Parcheggio_ID_seq" OWNER TO postgres;

--
-- TOC entry 4939 (class 0 OID 0)
-- Dependencies: 223
-- Name: Parcheggio_ID_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public."Parcheggio_ID_seq" OWNED BY public."Parcheggio"."ID";


--
-- TOC entry 226 (class 1259 OID 16476)
-- Name: Prenotazione; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."Prenotazione" (
    "ID" integer NOT NULL,
    date date,
    fasc_oraria character varying(20),
    id_utente integer,
    id_parch integer,
    num_posto character varying(5),
    tot_speo numeric,
    stato character varying(20),
    data_mod date
);


ALTER TABLE public."Prenotazione" OWNER TO postgres;

--
-- TOC entry 225 (class 1259 OID 16475)
-- Name: Prenotazione_ID_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public."Prenotazione_ID_seq"
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public."Prenotazione_ID_seq" OWNER TO postgres;

--
-- TOC entry 4940 (class 0 OID 0)
-- Dependencies: 225
-- Name: Prenotazione_ID_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public."Prenotazione_ID_seq" OWNED BY public."Prenotazione"."ID";


--
-- TOC entry 220 (class 1259 OID 16410)
-- Name: Utilizzatore; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public."Utilizzatore" (
    "ID" integer NOT NULL,
    nome character varying(50),
    cogn character varying(50),
    email character varying(40) NOT NULL,
    passw character varying(40),
    targa character varying(10),
    tip_auto character varying(10),
    ch_gest character varying(50),
    ind character varying(60),
    cap character varying(5),
    citta character varying(50)
);


ALTER TABLE public."Utilizzatore" OWNER TO postgres;

--
-- TOC entry 219 (class 1259 OID 16409)
-- Name: Utilizzatore_ID_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public."Utilizzatore_ID_seq"
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public."Utilizzatore_ID_seq" OWNER TO postgres;

--
-- TOC entry 4941 (class 0 OID 0)
-- Dependencies: 219
-- Name: Utilizzatore_ID_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public."Utilizzatore_ID_seq" OWNED BY public."Utilizzatore"."ID";


--
-- TOC entry 4764 (class 2604 OID 16450)
-- Name: Borsellino ID; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Borsellino" ALTER COLUMN "ID" SET DEFAULT nextval('public."Borsellino_ID_seq"'::regclass);


--
-- TOC entry 4762 (class 2604 OID 16406)
-- Name: Gestore ID; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Gestore" ALTER COLUMN "ID" SET DEFAULT nextval('public."Gestore_ID_seq"'::regclass);


--
-- TOC entry 4765 (class 2604 OID 16464)
-- Name: Parcheggio ID; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Parcheggio" ALTER COLUMN "ID" SET DEFAULT nextval('public."Parcheggio_ID_seq"'::regclass);


--
-- TOC entry 4766 (class 2604 OID 16479)
-- Name: Prenotazione ID; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Prenotazione" ALTER COLUMN "ID" SET DEFAULT nextval('public."Prenotazione_ID_seq"'::regclass);


--
-- TOC entry 4763 (class 2604 OID 16413)
-- Name: Utilizzatore ID; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Utilizzatore" ALTER COLUMN "ID" SET DEFAULT nextval('public."Utilizzatore_ID_seq"'::regclass);


--
-- TOC entry 4777 (class 2606 OID 16454)
-- Name: Borsellino Borsellino_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Borsellino"
    ADD CONSTRAINT "Borsellino_pkey" PRIMARY KEY ("ID");


--
-- TOC entry 4771 (class 2606 OID 16408)
-- Name: Gestore Gestore_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Gestore"
    ADD CONSTRAINT "Gestore_pkey" PRIMARY KEY ("ID");


--
-- TOC entry 4779 (class 2606 OID 16468)
-- Name: Parcheggio Parcheggio_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Parcheggio"
    ADD CONSTRAINT "Parcheggio_pkey" PRIMARY KEY ("ID");


--
-- TOC entry 4781 (class 2606 OID 16481)
-- Name: Prenotazione Prenotazione_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Prenotazione"
    ADD CONSTRAINT "Prenotazione_pkey" PRIMARY KEY ("ID");


--
-- TOC entry 4775 (class 2606 OID 16415)
-- Name: Utilizzatore Utilizzatore_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Utilizzatore"
    ADD CONSTRAINT "Utilizzatore_pkey" PRIMARY KEY ("ID");


--
-- TOC entry 4773 (class 2606 OID 16422)
-- Name: Gestore email; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Gestore"
    ADD CONSTRAINT email UNIQUE (email);


--
-- TOC entry 4769 (class 2606 OID 16484)
-- Name: Prenotazione stato; Type: CHECK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE public."Prenotazione"
    ADD CONSTRAINT stato CHECK (((stato)::text = ANY ((ARRAY['attiva'::character varying, 'modificata'::character varying, 'cancellata'::character varying])::text[]))) NOT VALID;


--
-- TOC entry 4768 (class 2606 OID 16469)
-- Name: Parcheggio tip_auto; Type: CHECK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE public."Parcheggio"
    ADD CONSTRAINT tip_auto CHECK (((tip_auto)::text = ANY ((ARRAY['suv'::character varying, 'utilitaria'::character varying])::text[]))) NOT VALID;


--
-- TOC entry 4767 (class 2606 OID 16428)
-- Name: Utilizzatore veicolo; Type: CHECK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE public."Utilizzatore"
    ADD CONSTRAINT veicolo CHECK (((tip_auto)::text = ANY ((ARRAY['suv'::character varying, 'utilitaria'::character varying])::text[]))) NOT VALID;


--
-- TOC entry 4782 (class 2606 OID 16423)
-- Name: Utilizzatore ch_gest; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Utilizzatore"
    ADD CONSTRAINT ch_gest FOREIGN KEY (ch_gest) REFERENCES public."Gestore"(email) NOT VALID;


--
-- TOC entry 4784 (class 2606 OID 16518)
-- Name: Parcheggio ch_gest; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Parcheggio"
    ADD CONSTRAINT ch_gest FOREIGN KEY (id_gestore) REFERENCES public."Gestore"("ID") ON DELETE CASCADE;


--
-- TOC entry 4785 (class 2606 OID 16490)
-- Name: Prenotazione ch_parch; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Prenotazione"
    ADD CONSTRAINT ch_parch FOREIGN KEY (id_parch) REFERENCES public."Parcheggio"("ID") NOT VALID;


--
-- TOC entry 4786 (class 2606 OID 16485)
-- Name: Prenotazione ch_utilizzatore; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Prenotazione"
    ADD CONSTRAINT ch_utilizzatore FOREIGN KEY (id_utente) REFERENCES public."Utilizzatore"("ID") NOT VALID;


--
-- TOC entry 4783 (class 2606 OID 16455)
-- Name: Borsellino ch_utli; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public."Borsellino"
    ADD CONSTRAINT ch_utli FOREIGN KEY (id_utilizz) REFERENCES public."Utilizzatore"("ID") NOT VALID;


-- Completed on 2025-06-13 14:30:05

--
-- PostgreSQL database dump complete
--

