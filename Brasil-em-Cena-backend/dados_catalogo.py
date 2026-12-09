from database import conectar

# Dados iniciais do catálogo (5 eixos e 11 filmes).
# São usados pelo seed.py e também quando a API sobe com o banco vazio
# (por exemplo, se o arquivo .db for apagado).

EIXOS = [
    {
        "id": 1,
        "slug": "agraria",
        "nome": "Questão agrária e conflitos no campo",
        "descricao": "Concentração de terras, conflitos rurais e relações de trabalho no campo."
    },
    {
        "id": 2,
        "slug": "urbanizacao",
        "nome": "Urbanização, desigualdade social e problemas socioespaciais",
        "descricao": "Crescimento urbano, segregação socioespacial e desigualdades nas cidades."
    },
    {
        "id": 3,
        "slug": "ambiente",
        "nome": "Meio ambiente e sustentabilidade",
        "descricao": "Preservação ambiental, impactos das atividades humanas e questões socioambientais."
    },
    {
        "id": 4,
        "slug": "regional",
        "nome": "Desigualdades regionais e migração",
        "descricao": "Diferenças regionais brasileiras e processos migratórios, com atenção ao sertão nordestino."
    },
    {
        "id": 5,
        "slug": "indigenas",
        "nome": "Povos indígenas, territorialidade e diversidade cultural",
        "descricao": "Identidade, território, cultura e diversidade dos povos brasileiros."
    }
]

FILMES = [
    {
        "id": 1,
        "slug": "bacurau",
        "titulo": "Bacurau",
        "ano": 2019,
        "direcao": "Kleber Mendonça Filho e Juliano Dornelles",
        "eixos": [
            "agraria",
            "ambiente",
            "regional"
        ],
        "poster": "https://s3-vuzi.s3.us-east-1.amazonaws.com/3print/clients/782/30x45-C0664-BACURAU.jpg",
        "sinopse": "Em um futuro próximo, os moradores de Bacurau, povoado fictício do sertão pernambucano, percebem que a comunidade desapareceu dos mapas e passa a ser alvo de uma ameaça externa. Diante da violência e da tentativa de controle de seu território, os habitantes se organizam para resistir.",
        "contexto_geografico": "A obra permite discutir território como espaço apropriado e disputado, relações de poder, vulnerabilidade de comunidades interioranas e desigualdade na distribuição de infraestrutura e reconhecimento estatal. A disputa em torno de Bacurau também pode ser relacionada à exploração de territórios por agentes externos. A paisagem sertaneja compõe a narrativa, mas o conflito central é político e territorial; por ser ficcional, o filme não deve ser apresentado como registro documental do sertão.",
        "repertorio_enem": "No filme brasileiro Bacurau (2019), dirigido por Kleber Mendonça Filho e Juliano Dornelles, uma comunidade do sertão pernambucano sofre uma tentativa de apagamento e dominação por agentes externos. A narrativa evidencia como o controle do território envolve relações de poder e pode ameaçar a autonomia de populações marginalizadas. Essa representação ajuda a discutir a desigualdade territorial no Brasil, marcada pela distribuição assimétrica de recursos, visibilidade política e capacidade de decisão sobre os espaços."
    },
    {
        "id": 2,
        "slug": "narradores-de-jave",
        "titulo": "Narradores de Javé",
        "ano": 2003,
        "direcao": "Eliane Caffé",
        "eixos": [
            "agraria",
            "ambiente"
        ],
        "poster": "https://upload.wikimedia.org/wikipedia/pt/3/35/Narradores_de_Jav%C3%A9.jpg?utm_source=pt.wikipedia.org&utm_campaign=index&utm_content=original",
        "sinopse": "Os moradores do pequeno povoado de Javé descobrem que a localidade poderá ser inundada pela construção de uma usina hidrelétrica. Para tentar impedir o desaparecimento do lugar, decidem registrar por escrito a história da comunidade, embora boa parte dos habitantes não saiba escrever e existam versões diferentes sobre o passado.",
        "contexto_geografico": "O filme aborda os impactos socioespaciais de grandes obras de infraestrutura, especialmente barragens e hidrelétricas: inundação de áreas habitadas, deslocamento compulsório, perda de referências territoriais e transformação das relações entre população e lugar. Também permite discutir memória coletiva e patrimônio imaterial. A comunidade fictícia funciona como representação de conflitos que podem ocorrer em projetos hidrelétricos reais.",
        "repertorio_enem": "Em Narradores de Javé (2003), de Eliane Caffé, uma comunidade ameaçada pela construção de uma hidrelétrica tenta preservar sua história diante da possibilidade de ter seu território inundado. O filme evidencia que grandes obras de infraestrutura não produzem apenas mudanças econômicas e energéticas: elas também podem provocar deslocamentos populacionais, ruptura de vínculos comunitários e apagamento de memórias locais. Assim, a obra pode fundamentar uma discussão sobre a necessidade de planejamento territorial que considere os direitos das populações atingidas."
    },
    {
        "id": 3,
        "slug": "que-horas-ela-volta",
        "titulo": "Que Horas Ela Volta?",
        "ano": 2015,
        "direcao": "Anna Muylaert",
        "eixos": [
            "urbanizacao",
            "regional"
        ],
        "poster": "https://cinema-em-cena.nyc3.cdn.digitaloceanspaces.com/reviews/1421/pLtU6oXgLmw3MweUMIALDlJYYDk.jpg",
        "sinopse": "Val, uma mulher pernambucana, trabalha como empregada doméstica e babá na casa de uma família de classe alta em São Paulo, enquanto sua filha Jéssica permanece em Pernambuco. Anos depois, Jéssica vai à capital paulista para prestar vestibular, e sua presença altera as relações e hierarquias estabelecidas na casa.",
        "contexto_geografico": "A narrativa permite analisar migração interna, deslocamento de trabalhadoras nordestinas para grandes centros, divisão social do espaço urbano e desigualdade de classe. A própria casa revela uma fronteira socioespacial: empregados e patrões compartilham o mesmo endereço, mas ocupam ambientes e posições hierarquicamente separados. O filme também abre discussão sobre mobilidade social e acesso desigual à educação.",
        "repertorio_enem": "O longa Que Horas Ela Volta? (2015), dirigido por Anna Muylaert, acompanha Val, uma trabalhadora doméstica que migra de Pernambuco para São Paulo em busca de melhores condições de vida, deixando a filha em sua terra natal. Ao representar as hierarquias presentes no espaço doméstico e a distância social entre patrões e empregados, a obra evidencia que a desigualdade urbana não se expressa apenas na separação entre bairros, mas também nas relações cotidianas e no acesso desigual a oportunidades. O filme pode ser mobilizado em redações sobre desigualdade social, trabalho doméstico, migração e mobilidade social."
    },
    {
        "id": 4,
        "slug": "central-do-brasil",
        "titulo": "Central do Brasil",
        "ano": 1998,
        "direcao": "Walter Salles",
        "eixos": [
            "urbanizacao",
            "regional"
        ],
        "poster": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ_pI43LsfjGYGouBix-LrJEnQrPcbvJc5ozkyFZo9Je-x43Mio9cDuUDu0dbzShXt39y3plaYaC3-UCzW3EMQGY_Md8AjTRZ37x6FDEpY&s=10",
        "sinopse": "Dora escreve cartas para pessoas que não sabem ler ou escrever na estação Central do Brasil, no Rio de Janeiro. Depois que Josué, um menino que perde a mãe, fica sozinho, Dora decide acompanhá-lo em uma viagem pelo interior do Nordeste para que ele encontre o pai.",
        "contexto_geografico": "A trajetória entre a metrópole carioca e localidades do interior nordestino permite discutir mobilidade territorial, redes de transporte, contrastes entre espaços urbanos e rurais e desigualdades regionais. A estação ferroviária aparece como espaço de circulação de pessoas e de encontro entre diferentes trajetórias sociais. A obra também permite refletir sobre analfabetismo e acesso desigual a serviços e direitos.",
        "repertorio_enem": "Em Central do Brasil (1998), de Walter Salles, a viagem de Dora e Josué entre o Rio de Janeiro e o interior nordestino expõe diferentes realidades sociais e territoriais do país. O deslocamento dos personagens permite observar os contrastes entre a metrópole e pequenas localidades, além das desigualdades no acesso a serviços e oportunidades. Dessa forma, o filme pode ser utilizado para discutir desigualdades regionais, mobilidade territorial e exclusão social, sem reduzir o Nordeste a uma representação homogênea de pobreza."
    },
    {
        "id": 5,
        "slug": "o-auto-da-compadecida",
        "titulo": "O Auto da Compadecida",
        "ano": 2000,
        "direcao": "Guel Arraes",
        "eixos": [
            "regional"
        ],
        "poster": "https://m.media-amazon.com/images/M/MV5BYzE4YzlmNjctNGFmOC00Nzg3LWFlOWQtMDU4YTA0MTJhODY3XkEyXkFqcGc@._V1_.jpg",
        "sinopse": "Ambientada em Taperoá, no sertão da Paraíba, a história acompanha João Grilo e Chicó, dois homens pobres que tentam sobreviver por meio de pequenos trabalhos e artimanhas. Em meio a situações cômicas, a narrativa apresenta relações de poder, religiosidade, desigualdade e conflitos no cotidiano da comunidade.",
        "contexto_geografico": "O filme representa aspectos da vida social no sertão nordestino e permite discutir semiárido, condições de vida, desigualdade socioeconômica e relações entre população e ambiente. É importante evitar a leitura determinista de que a seca, isoladamente, explica a pobreza: a vulnerabilidade regional também está ligada a fatores históricos, políticos, econômicos e à distribuição desigual de recursos. Por ser uma ficção cômica, a obra é repertório cultural, não levantamento socioeconômico.",
        "repertorio_enem": "Em O Auto da Compadecida (2000), dirigido por Guel Arraes e ambientado no sertão paraibano, João Grilo e Chicó enfrentam a pobreza e as desigualdades presentes na comunidade em que vivem. A obra oferece uma representação cultural do semiárido e permite discutir como as condições ambientais se articulam a fatores sociais e históricos. Em uma redação, o filme pode ser relacionado à persistência das desigualdades regionais, destacando que a vulnerabilidade do sertão não deve ser atribuída exclusivamente às condições naturais, mas também à concentração de recursos e à ausência de oportunidades."
    },
    {
        "id": 6,
        "slug": "o-caminho-das-nuvens",
        "titulo": "O Caminho das Nuvens",
        "ano": 2003,
        "direcao": "Vicente Amorim",
        "eixos": [
            "regional"
        ],
        "poster": "https://upload.wikimedia.org/wikipedia/pt/f/f6/O_Caminho_das_Nuvens.jpg?utm_source=pt.wikipedia.org&utm_campaign=index&utm_content=original",
        "sinopse": "Romão, desempregado, parte da Paraíba em direção ao Rio de Janeiro com a esposa Rose e os cinco filhos. A família percorre milhares de quilômetros de bicicleta em busca de trabalho e de uma renda que permita melhorar suas condições de vida.",
        "contexto_geografico": "A viagem evidencia a migração interna motivada por dificuldades econômicas e pela busca de emprego. O percurso entre o Nordeste e o Sudeste permite discutir desigualdades regionais, concentração de oportunidades, mobilidade espacial e redes de deslocamento. O filme também mostra como a migração afeta a organização familiar e expõe os migrantes a situações de solidariedade, precariedade e discriminação.",
        "repertorio_enem": "O filme O Caminho das Nuvens (2003), de Vicente Amorim, retrata uma família que sai da Paraíba e atravessa o país em direção ao Rio de Janeiro em busca de trabalho e melhores condições de vida. A jornada representa a migração interna impulsionada pela distribuição desigual de oportunidades entre as regiões brasileiras. Assim, a obra pode ser citada em discussões sobre êxodo, mobilidade populacional e desigualdades regionais, demonstrando que os deslocamentos muitas vezes são respostas à falta de emprego e de condições dignas de permanência no lugar de origem."
    },
    {
        "id": 7,
        "slug": "vidas-secas",
        "titulo": "Vidas Secas",
        "ano": 1963,
        "direcao": "Nelson Pereira dos Santos",
        "eixos": [
            "regional"
        ],
        "poster": "https://m.media-amazon.com/images/M/MV5BMjE4MzY3NDU3Nl5BMl5BanBnXkFtZTcwNjQ1MDkzMQ@@._V1_.jpg",
        "sinopse": "Baseado no romance de Graciliano Ramos, o filme acompanha Fabiano, Sinhá Vitória, os dois filhos e a cachorra Baleia. Pressionada pela seca e pela pobreza, a família percorre o sertão em busca de meios de sobrevivência, passando por relações de exploração e insegurança.",
        "contexto_geografico": "A obra permite estudar o semiárido brasileiro, a irregularidade das chuvas, a vulnerabilidade socioeconômica e os deslocamentos associados à seca. Também permite problematizar o determinismo ambiental: a estiagem é um fator importante, mas seus efeitos são agravados pela concentração fundiária, pela pobreza e pelo acesso desigual à água, à terra e às políticas públicas. O filme retrata a migração como estratégia de sobrevivência.",
        "repertorio_enem": "Em Vidas Secas (1963), adaptação cinematográfica dirigida por Nelson Pereira dos Santos, uma família de retirantes percorre o sertão nordestino para escapar da seca e da miséria. A narrativa demonstra como os fenômenos climáticos podem intensificar situações de vulnerabilidade, sobretudo quando associados à concentração de terras e à falta de acesso a recursos básicos. Desse modo, a obra pode fundamentar uma discussão sobre insegurança hídrica, desigualdade regional e migração forçada, evitando atribuir a pobreza sertaneja apenas a fatores naturais."
    },
    {
        "id": 8,
        "slug": "a-lei-da-agua",
        "titulo": "A Lei da Água (Novo Código Florestal)",
        "ano": 2014,
        "direcao": "André D’Elia",
        "eixos": [
            "ambiente",
            "agraria"
        ],
        "poster": "https://m.media-amazon.com/images/S/pv-target-images/f0a34a8c2a886dd6bc6b3847cddb48c15c5e072a67b4f91c3d7c79996e56ad26.jpg",
        "sinopse": "Documentário que examina as mudanças e controvérsias em torno do Código Florestal brasileiro. Por meio de entrevistas com ambientalistas, ruralistas, cientistas e agricultores, discute os efeitos da legislação sobre florestas, água, ar, solo, produção de alimentos e conservação ambiental.",
        "contexto_geografico": "O documentário aborda a relação entre legislação ambiental, uso e ocupação do solo, desmatamento, recursos hídricos e atividades agropecuárias. Permite discutir bacias hidrográficas, preservação de vegetação nativa, conflitos entre conservação e produção e os efeitos territoriais das decisões políticas.",
        "repertorio_enem": "O documentário A Lei da Água (2014), dirigido por André D’Elia, discute as mudanças no Código Florestal e seus possíveis efeitos sobre a conservação das florestas, os recursos hídricos e a produção agrícola. A obra evidencia que as decisões sobre legislação ambiental interferem diretamente no uso do território e na disponibilidade de recursos naturais. Por isso, pode ser mobilizada em redações sobre desmatamento, crise hídrica, sustentabilidade e conflitos entre interesses econômicos e preservação ambiental."
    },
    {
        "id": 9,
        "slug": "martirio",
        "titulo": "Martírio",
        "ano": 2016,
        "direcao": "Vincent Carelli, Ernesto de Carvalho e Tatiana Almeida",
        "eixos": [
            "indigenas",
            "agraria"
        ],
        "poster": "https://nucleopiratininga.org.br/wp-content/uploads/2017/04/Filme-Mart%C3%ADrio.png",
        "sinopse": "O documentário acompanha a luta do povo Guarani Kaiowá pela retomada de territórios tradicionais, recuperando registros e relatos de conflitos fundiários, violência e resistência. A obra investiga a disputa entre comunidades indígenas e forças ligadas à expansão do agronegócio.",
        "contexto_geografico": "O filme permite discutir território indígena como espaço de existência material, cultural e espiritual, demarcação de terras, conflitos fundiários e avanço de atividades agropecuárias. Também aborda territorialização, desterritorialização e resistência. A terra não é apenas um recurso econômico, mas também base de identidade, memória, organização social e continuidade cultural.",
        "repertorio_enem": "No documentário Martírio (2016), dirigido por Vincent Carelli, Ernesto de Carvalho e Tatiana Almeida, é retratada a luta dos Guarani Kaiowá pela retomada de seus territórios tradicionais diante de conflitos com interesses ligados ao agronegócio. A obra evidencia que a questão fundiária brasileira envolve não apenas a distribuição de propriedades, mas também o reconhecimento dos direitos territoriais e culturais dos povos indígenas. Assim, o filme pode ser utilizado em redações sobre demarcação de terras, violência no campo e proteção da diversidade cultural."
    },
    {
        "id": 10,
        "slug": "ilha-das-flores",
        "titulo": "Ilha das Flores",
        "ano": 1989,
        "direcao": "Jorge Furtado",
        "eixos": [
            "urbanizacao",
            "ambiente"
        ],
        "poster": "https://m.media-amazon.com/images/S/pv-target-images/b66322f13dfe5c43ecd2194327a84977f04e0c7533fe25128c74961af2148565.jpg",
        "sinopse": "O curta acompanha o percurso de um tomate, desde a produção e a comercialização até o descarte no lixo, revelando a cadeia de consumo e as desigualdades que determinam quem tem acesso aos alimentos e quem vive em condições precárias. A narrativa utiliza ironia para expor contradições da sociedade de consumo.",
        "contexto_geografico": "A obra permite analisar consumo, circulação de mercadorias, produção de resíduos sólidos, destino do lixo, desigualdade socioespacial e insegurança alimentar. Mostra que a proximidade física de alimentos descartados não significa acesso igualitário a eles: as relações econômicas e sociais definem quem consome e quem permanece excluído.",
        "repertorio_enem": "No curta-metragem Ilha das Flores (1989), de Jorge Furtado, o percurso de um tomate — da produção ao descarte — revela as contradições da sociedade de consumo e a desigualdade no acesso aos alimentos. A obra demonstra que a fome não pode ser explicada simplesmente pela inexistência de comida, pois também está relacionada à pobreza, à distribuição desigual de renda e à organização dos circuitos de produção e consumo. O filme pode fundamentar discussões sobre insegurança alimentar, desigualdade socioespacial e gestão de resíduos."
    },
    {
        "id": 11,
        "slug": "estou-me-guardando-para-quando-o-carnaval-chegar",
        "titulo": "Estou Me Guardando para Quando o Carnaval Chegar",
        "ano": 2019,
        "direcao": "Marcelo Gomes",
        "eixos": [
            "urbanizacao",
            "agraria"
        ],
        "poster": "https://upload.wikimedia.org/wikipedia/pt/2/2b/Estou_me_guardando_2019.jpg?utm_source=pt.wikipedia.org&utm_campaign=index&utm_content=original",
        "sinopse": "O documentário retrata Toritama, no Agreste pernambucano, município cuja economia passou a ser fortemente marcada pela produção de jeans em pequenas oficinas e fábricas. Os moradores trabalham intensamente ao longo do ano e costumam interromper a rotina durante o Carnaval, quando vendem bens para viajar e descansar.",
        "contexto_geografico": "A obra permite estudar a reorganização econômica do território, a expansão da indústria têxtil no interior nordestino, a produção flexível, o trabalho informal ou por conta própria e as relações entre globalização e economias locais. Também possibilita discutir precarização, jornadas extensas e transformação de uma localidade cuja dinâmica passa a girar em torno de uma cadeia produtiva.",
        "repertorio_enem": "O documentário Estou Me Guardando para Quando o Carnaval Chegar (2019), de Marcelo Gomes, retrata a cidade de Toritama, no Agreste pernambucano, onde a produção de jeans reorganiza o cotidiano e as relações de trabalho. A obra evidencia como a integração de economias locais às cadeias produtivas pode gerar renda e dinamizar o território, mas também naturalizar jornadas extensas e formas precárias de trabalho. O filme pode ser citado em redações sobre globalização, transformações do espaço econômico, informalidade e direitos trabalhistas."
    }
]


def popular_catalogo(conexao):
    """Insere os eixos, os filmes e a ligação entre eles (tabela filme_eixos)."""
    for eixo in EIXOS:
        conexao.execute(
            "INSERT INTO eixos_tematicos (id, slug, nome, descricao) VALUES (?, ?, ?, ?)",
            (eixo["id"], eixo["slug"], eixo["nome"], eixo["descricao"]),
        )

    id_do_eixo = {eixo["slug"]: eixo["id"] for eixo in EIXOS}

    for filme in FILMES:
        conexao.execute(
            """INSERT INTO filmes (id, slug, titulo, ano, direcao, poster, sinopse,
                   contexto_geografico, repertorio_enem)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                filme["id"],
                filme["slug"],
                filme["titulo"],
                filme["ano"],
                filme["direcao"],
                filme["poster"],
                filme["sinopse"],
                filme["contexto_geografico"],
                filme["repertorio_enem"],
            ),
        )
        # a ordem em que os eixos são inseridos é a ordem em que aparecem na API
        for slug_do_eixo in filme["eixos"]:
            conexao.execute(
                "INSERT INTO filme_eixos (filme_id, eixo_id) VALUES (?, ?)",
                (filme["id"], id_do_eixo[slug_do_eixo]),
            )

    conexao.commit()


def popular_catalogo_se_vazio():
    """Chamada pelo main.py: só popula se ainda não existir nenhum eixo."""
    conexao = conectar()
    total = conexao.execute("SELECT COUNT(*) FROM eixos_tematicos").fetchone()[0]
    if total == 0:
        popular_catalogo(conexao)
    conexao.close()
