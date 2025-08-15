from flask import Flask, render_template

app = Flask(__name__)

# Dados de todos os 30 times da NBA com seus jogadores e história
teams_data = {
    'lakers': {
        'name': 'Los Angeles Lakers',
        'logo': 'lakers.png',
        'players': [
            {'name': 'LeBron James', 'number': 23},
            {'name': 'Anthony Davis', 'number': 3},
            {'name': 'D\'Angelo Russell', 'number': 1},
            {'name': 'Austin Reaves', 'number': 15},
            {'name': 'Rui Hachimura', 'number': 28}
        ],
        'history': 'Fundado em 1947 em Minneapolis, o time foi nomeado em referência à "Terra dos Mil Lagos". Em 1960, a franquia se mudou para Los Angeles, onde se tornou uma das mais vitoriosas e glamorosas da NBA.'
    },
    'celtics': {
        'name': 'Boston Celtics',
        'logo': 'celtics.png',
        'players': [
            {'name': 'Jayson Tatum', 'number': 0},
            {'name': 'Jaylen Brown', 'number': 7},
            {'name': 'Kristaps Porzingis', 'number': 8},
            {'name': 'Derrick White', 'number': 9},
            {'name': 'Al Horford', 'number': 42}
        ],
        'history': 'Fundado em 1946, o Boston Celtics é uma das franquias mais tradicionais e vitoriosas da NBA. Conhecido por sua rivalidade histórica com os Lakers, o time construiu sua dinastia nas décadas de 1950 e 60, e continua sendo uma força na liga.'
    },
    'warriors': {
        'name': 'Golden State Warriors',
        'logo': 'warriors.png',
        'players': [
            {'name': 'Stephen Curry', 'number': 30},
            {'name': 'Klay Thompson', 'number': 11},
            {'name': 'Chris Paul', 'number': 3},
            {'name': 'Draymond Green', 'number': 23},
            {'name': 'Andrew Wiggins', 'number': 22}
        ],
        'history': 'A franquia foi fundada em 1946 em Filadélfia. Após se mudar para a Califórnia, ganhou o nome de Golden State. O time se tornou uma superpotência na década de 2010, com um estilo de jogo revolucionário e a conquista de múltiplos campeonatos.'
    },
    'bucks': {
        'name': 'Milwaukee Bucks',
        'logo': 'bucks.png',
        'players': [
            {'name': 'Giannis Antetokounmpo', 'number': 34},
            {'name': 'Damian Lillard', 'number': 0},
            {'name': 'Khris Middleton', 'number': 22},
            {'name': 'Brook Lopez', 'number': 11},
            {'name': 'Bobby Portis', 'number': 9}
        ],
        'history': 'Fundado em 1968, o Bucks teve um sucesso inicial nos anos 70 com a lenda Kareem Abdul-Jabbar. Após um longo período de reconstrução, o time voltou a ser uma potência na era de Giannis Antetokounmpo, conquistando o título em 2021.'
    },
    'suns': {
        'name': 'Phoenix Suns',
        'logo': 'suns.png',
        'players': [
            {'name': 'Kevin Durant', 'number': 35},
            {'name': 'Devin Booker', 'number': 1},
            {'name': 'Bradley Beal', 'number': 3},
            {'name': 'Jusuf Nurkic', 'number': 20},
            {'name': 'Grayson Allen', 'number': 8}
        ],
        'history': 'Os Suns foram fundados em 1968 como uma equipe de expansão. Embora o time nunca tenha conquistado um título da NBA, ele teve momentos de grande sucesso, chegando às Finais da NBA em 1976, 1993 e 2021.'
    },
    'nuggets': {
        'name': 'Denver Nuggets',
        'logo': 'denver.png',
        'players': [
            {'name': 'Nikola Jokic', 'number': 15},
            {'name': 'Jamal Murray', 'number': 27},
            {'name': 'Michael Porter Jr.', 'number': 1},
            {'name': 'Aaron Gordon', 'number': 50},
            {'name': 'Kentavious Caldwell-Pope', 'number': 5}
        ],
        'history': 'Fundado em 1967 como membro da ABA, o time de Denver se juntou à NBA em 1976. O nome "Nuggets" reflete a história de mineração da região. Em 2023, a equipe conquistou seu primeiro campeonato da NBA, liderada por Nikola Jokic.'
    },
    'heat': {
        'name': 'Miami Heat',
        'logo': 'heat.png',
        'players': [
            {'name': 'Jimmy Butler', 'number': 22},
            {'name': 'Bam Adebayo', 'number': 13},
            {'name': 'Tyler Herro', 'number': 14},
            {'name': 'Duncan Robinson', 'number': 55},
            {'name': 'Kyle Lowry', 'number': 7}
        ],
        'history': 'O Miami Heat foi fundado em 1988 como uma equipe de expansão. Nos anos 2000 e 2010, o time se estabeleceu como uma das forças da Conferência Leste, conquistando três títulos da NBA com equipes estelares, incluindo a era de Shaquille O\'Neal e a era do "Big Three" com LeBron James, Dwyane Wade e Chris Bosh.'
    },
    'clippers': {
        'name': 'Los Angeles Clippers',
        'logo': 'clippers.png',
        'players': [
            {'name': 'Kawhi Leonard', 'number': 2},
            {'name': 'Paul George', 'number': 13},
            {'name': 'James Harden', 'number': 1},
            {'name': 'Russell Westbrook', 'number': 0},
            {'name': 'Norman Powell', 'number': 24}
        ],
        'history': 'A franquia foi fundada em 1970 como Buffalo Braves, mudou-se para San Diego em 1978 e finalmente para Los Angeles em 1984, onde se tornou o Clippers. Embora tenha um histórico de desafios, o time se fortaleceu nos últimos anos com a chegada de grandes estrelas.'
    },
    'mavericks': {
        'name': 'Dallas Mavericks',
        'logo': 'dallas.png',
        'players': [
            {'name': 'Luka Doncic', 'number': 77},
            {'name': 'Kyrie Irving', 'number': 11},
            {'name': 'Tim Hardaway Jr.', 'number': 10},
            {'name': 'Dereck Lively II', 'number': 2},
            {'name': 'Dante Exum', 'number': 0}
        ],
        'history': 'Fundado em 1980, o nome do time foi escolhido por fãs. Os Mavericks conquistaram seu primeiro e único título da NBA em 2011, liderados por Dirk Nowitzki. Hoje, a equipe é conhecida por seu estilo de jogo dinâmico, centrado em Luka Doncic.'
    },
    'sixers': {
        'name': 'Philadelphia 76ers',
        'logo': 'philadelphia.png',
        'players': [
            {'name': 'Joel Embiid', 'number': 21},
            {'name': 'Tyrese Maxey', 'number': 0},
            {'name': 'Tobias Harris', 'number': 12},
            {'name': 'Kelly Oubre Jr.', 'number': 9},
            {'name': 'De\'Anthony Melton', 'number': 8}
        ],
        'history': 'A equipe foi fundada em 1946 como Syracuse Nationals. Em 1963, mudou-se para Filadélfia e foi renomeada para 76ers em homenagem à Declaração de Independência dos EUA. O time tem uma história rica, com títulos conquistados nas eras de Wilt Chamberlain e Julius Erving.'
    },
    'knicks': {
        'name': 'New York Knicks',
        'logo': 'knicks.png',
        'players': [
            {'name': 'Jalen Brunson', 'number': 11},
            {'name': 'OG Anunoby', 'number': 8},
            {'name': 'Julius Randle', 'number': 30},
            {'name': 'Donte DiVincenzo', 'number': 0},
            {'name': 'Josh Hart', 'number': 3}
        ],
        'history': 'O New York Knicks é uma das duas franquias fundadoras da NBA que ainda estão em sua cidade original. Fundado em 1946, o time tem uma história de altos e baixos, mas sua casa, o Madison Square Garden, continua sendo um dos templos do basquete mundial.'
    },
    'thunder': {
        'name': 'Oklahoma City Thunder',
        'logo': 'thunder.png',
        'players': [
            {'name': 'Shai Gilgeous-Alexander', 'number': 2},
            {'name': 'Chet Holmgren', 'number': 7},
            {'name': 'Jalen Williams', 'number': 8},
            {'name': 'Josh Giddey', 'number': 3},
            {'name': 'Luguentz Dort', 'number': 5}
        ],
        'history': 'A franquia foi fundada em 1967 como Seattle SuperSonics. Em 2008, o time se mudou para Oklahoma City e foi renomeado para Thunder. A equipe se destacou na década de 2010 com talentos como Kevin Durant, Russell Westbrook e James Harden, e hoje é um time jovem e promissor.'
    },
    'wolves': {
        'name': 'Minnesota Timberwolves',
        'logo': 'wolves.png',
        'players': [
            {'name': 'Anthony Edwards', 'number': 5},
            {'name': 'Karl-Anthony Towns', 'number': 32},
            {'name': 'Rudy Gobert', 'number': 27},
            {'name': 'Jaden McDaniels', 'number': 3},
            {'name': 'Mike Conley Jr.', 'number': 10}
        ],
        'history': 'O Minnesota Timberwolves foi fundado em 1989. O time teve seu auge no início dos anos 2000, liderado por Kevin Garnett, chegando às Finais da Conferência Oeste em 2004. Atualmente, a equipe é uma das mais fortes da liga, com uma defesa robusta.'
    },
    'rockets': {
        'name': 'Houston Rockets',
        'logo': 'rockets.png',
        'players': [
            {'name': 'Alperen Sengun', 'number': 28},
            {'name': 'Jalen Green', 'number': 4},
            {'name': 'Fred VanVleet', 'number': 5},
            {'name': 'Amen Thompson', 'number': 1},
            {'name': 'Jabari Smith Jr.', 'number': 10}
        ],
        'history': 'A franquia surgiu em 1967 como San Diego Rockets, mudando-se para Houston em 1971. O time é conhecido por seus dois títulos consecutivos na década de 1990, com Hakeem Olajuwon, e por seu estilo de jogo focado em estatísticas na era de James Harden.'
    },
    'jazz': {
        'name': 'Utah Jazz',
        'logo': 'jazz.png',
        'players': [
            {'name': 'Lauri Markkanen', 'number': 23},
            {'name': 'Keyonte George', 'number': 19},
            {'name': 'Collin Sexton', 'number': 2},
            {'name': 'Walker Kessler', 'number': 24},
            {'name': 'Taylor Hendricks', 'number': 0}
        ],
        'history': 'O time foi fundado como New Orleans Jazz em 1974. A equipe se mudou para Utah em 1979, onde se tornou o Utah Jazz. O auge da franquia foi nos anos 90, com a dupla Karl Malone e John Stockton, que dominou a Conferência Oeste por anos.'
    },
    'blazers': {
        'name': 'Portland Trail Blazers',
        'logo': 'blazers.png',
        'players': [
            {'name': 'Scoot Henderson', 'number': 0},
            {'name': 'Anfernee Simons', 'number': 1},
            {'name': 'Deandre Ayton', 'number': 2},
            {'name': 'Jerami Grant', 'number': 9},
            {'name': 'Shaedon Sharpe', 'number': 17}
        ],
        'history': 'Fundado em 1970, o Portland Trail Blazers conquistou seu único título da NBA em 1977. O time é conhecido por sua apaixonada torcida e por ter revelado grandes jogadores ao longo de sua história.'
    },
    'pelicans': {
        'name': 'New Orleans Pelicans',
        'logo': 'pelicans.png',
        'players': [
            {'name': 'Zion Williamson', 'number': 1},
            {'name': 'Brandon Ingram', 'number': 14},
            {'name': 'C.J. McCollum', 'number': 3},
            {'name': 'Trey Murphy III', 'number': 25},
            {'name': 'Herb Jones', 'number': 5}
        ],
        'history': 'A equipe foi criada em 2002 como New Orleans Hornets, após a realocação da franquia de Charlotte. Em 2013, o time mudou de nome para Pelicans. Embora seja uma franquia jovem, já teve jogadores de destaque como Anthony Davis e agora Zion Williamson.'
    },
    'kings': {
        'name': 'Sacramento Kings',
        'logo': 'kings.png',
        'players': [
            {'name': 'De\'Aaron Fox', 'number': 5},
            {'name': 'Domantas Sabonis', 'number': 10},
            {'name': 'Keegan Murray', 'number': 13},
            {'name': 'Kevin Huerter', 'number': 9},
            {'name': 'Harrison Barnes', 'number': 40}
        ],
        'history': 'O Sacramento Kings tem uma das histórias mais longas da liga, com raízes em Rochester, Nova York, nos anos 40. O time se mudou várias vezes antes de se estabelecer em Sacramento em 1985. A equipe teve grande sucesso no início dos anos 2000, com um estilo de jogo ofensivo e de alto ritmo.'
    },
    'spurs': {
        'name': 'San Antonio Spurs',
        'logo': 'spurs.png',
        'players': [
            {'name': 'Victor Wembanyama', 'number': 1},
            {'name': 'Keldon Johnson', 'number': 3},
            {'name': 'Jeremy Sochan', 'number': 10},
            {'name': 'Devin Vassell', 'number': 24},
            {'name': 'Tre Jones', 'number': 33}
        ],
        'history': 'Fundado em 1967 como Dallas Chaparrals na ABA, a equipe se mudou para San Antonio em 1973 e se juntou à NBA em 1976. O Spurs construiu uma dinastia nos anos 2000, conquistando cinco títulos da NBA sob a liderança de Gregg Popovich e Tim Duncan.'
    },
    'grizzlies': {
        'name': 'Memphis Grizzlies',
        'logo': 'grizzlies.png',
        'players': [
            {'name': 'Ja Morant', 'number': 12},
            {'name': 'Desmond Bane', 'number': 22},
            {'name': 'Jaren Jackson Jr.', 'number': 13},
            {'name': 'Marcus Smart', 'number': 36},
            {'name': 'Brandon Clarke', 'number': 15}
        ],
        'history': 'A franquia foi fundada em 1995 em Vancouver, Canadá. Após um começo difícil, a equipe se mudou para Memphis em 2001. Nos últimos anos, o time se destacou por seu estilo de jogo físico e aguerrido, conhecido como "Grit and Grind".'
    },
    'hawks': {
        'name': 'Atlanta Hawks',
        'logo': 'hawks.png',
        'players': [
            {'name': 'Trae Young', 'number': 11},
            {'name': 'Dejounte Murray', 'number': 5},
            {'name': 'Clint Capela', 'number': 15},
            {'name': 'Jalen Johnson', 'number': 2},
            {'name': 'Bogdan Bogdanovic', 'number': 13}
        ],
        'history': 'A franquia foi fundada em 1946 como Tri-Cities Blackhawks. Após passar por Milwaukee e St. Louis, a equipe se estabeleceu em Atlanta em 1968. O Hawks tem uma história rica, com o auge sendo o título conquistado em 1958 em St. Louis.'
    },
    'hornets': {
        'name': 'Charlotte Hornets',
        'logo': 'hornets.png',
        'players': [
            {'name': 'LaMelo Ball', 'number': 1},
            {'name': 'Brandon Miller', 'number': 24},
            {'name': 'Miles Bridges', 'number': 0},
            {'name': 'Terry Rozier', 'number': 3},
            {'name': 'Mark Williams', 'number': 5}
        ],
        'history': 'O Charlotte Hornets foi fundado em 1988 como uma equipe de expansão. Em 2002, a equipe se mudou para New Orleans. Em 2004, a NBA concedeu uma nova franquia de expansão para Charlotte, que se tornou o Charlotte Bobcats. Em 2014, o time reassumiu o nome histórico de Hornets e o legado da franquia original.'
    },
    'pacers': {
        'name': 'Indiana Pacers',
        'logo': 'pacers.png',
        'players': [
            {'name': 'Tyrese Haliburton', 'number': 0},
            {'name': 'Pascal Siakam', 'number': 43},
            {'name': 'Myles Turner', 'number': 33},
            {'name': 'Buddy Hield', 'number': 24},
            {'name': 'Obi Toppin', 'number': 1}
        ],
        'history': 'A equipe foi fundada em 1967 e teve grande sucesso na American Basketball Association (ABA), conquistando três campeonatos antes de se juntar à NBA em 1976. O time é conhecido por ter um dos elencos mais competitivos da liga, liderado por Tyrese Haliburton.'
    },
    'raptors': {
        'name': 'Toronto Raptors',
        'logo': 'raptors.png',
        'players': [
            {'name': 'Scottie Barnes', 'number': 4},
            {'name': 'RJ Barrett', 'number': 9},
            {'name': 'Immanuel Quickley', 'number': 5},
            {'name': 'Jakob Poeltl', 'number': 19},
            {'name': 'Bruce Brown', 'number': 11}
        ],
        'history': 'O Toronto Raptors foi fundado em 1995 como a primeira franquia de basquete no Canadá. A equipe cresceu em popularidade e se tornou uma potência nos anos 2010, conquistando seu primeiro e único título da NBA em 2019.'
    },
    'cavaliers': {
        'name': 'Cleveland Cavaliers',
        'logo': 'cavaliers.png',
        'players': [
            {'name': 'Donovan Mitchell', 'number': 45},
            {'name': 'Darius Garland', 'number': 10},
            {'name': 'Evan Mobley', 'number': 4},
            {'name': 'Jarrett Allen', 'number': 31},
            {'name': 'Caris LeVert', 'number': 3}
        ],
        'history': 'Fundado em 1970, o Cleveland Cavaliers teve um sucesso inicial nos anos 70. O time teve seu auge nas eras de LeBron James, que o levou a quatro Finais da NBA e ao único título da história da franquia, em 2016.'
    },
    'magic': {
        'name': 'Orlando Magic',
        'logo': 'magic.png',
        'players': [
            {'name': 'Paolo Banchero', 'number': 5},
            {'name': 'Franz Wagner', 'number': 22},
            {'name': 'Jalen Suggs', 'number': 4},
            {'name': 'Wendell Carter Jr.', 'number': 34},
            {'name': 'Cole Anthony', 'number': 50}
        ],
        'history': 'Fundado em 1989, o Orlando Magic teve um sucesso inicial com Shaquille O\'Neal e Penny Hardaway. O time chegou às Finais da NBA em 1995 e 2009, liderado por Dwight Howard. Atualmente, a equipe é jovem e promissora.'
    },
    'wizards': {
        'name': 'Washington Wizards',
        'logo': 'wizards.png',
        'players': [
            {'name': 'Kyle Kuzma', 'number': 33},
            {'name': 'Jordan Poole', 'number': 13},
            {'name': 'Bilal Coulibaly', 'number': 21},
            {'name': 'Deni Avdija', 'number': 8},
            {'name': 'Tyus Jones', 'number': 5}
        ],
        'history': 'A franquia foi fundada em 1961 como Chicago Packers. Em 1973, mudou-se para a área de Washington, DC. O time ganhou seu único campeonato da NBA em 1978. Em 1997, foi renomeado para Washington Wizards.'
    },
    'pistons': {
        'name': 'Detroit Pistons',
        'logo': 'pistons.png',
        'players': [
            {'name': 'Cade Cunningham', 'number': 2},
            {'name': 'Jaden Ivey', 'number': 23},
            {'name': 'Ausar Thompson', 'number': 9},
            {'name': 'Jalen Duren', 'number': 0},
            {'name': 'Bojan Bogdanovic', 'number': 44}
        ],
        'history': 'A equipe foi fundada em 1941 como Fort Wayne Zollner Pistons. A franquia se mudou para Detroit em 1957. O time é conhecido por seus títulos conquistados nas eras dos "Bad Boys" no final dos anos 80 e de Chauncey Billups nos anos 2000.'
    },
    'nets': {
        'name': 'Brooklyn Nets',
        'logo': 'nets.png',
        'players': [
            {'name': 'Mikal Bridges', 'number': 1},
            {'name': 'Cam Thomas', 'number': 24},
            {'name': 'Nic Claxton', 'number': 33},
            {'name': 'Dorian Finney-Smith', 'number': 28},
            {'name': 'Dennis Schroder', 'number': 17}
        ],
        'history': 'A franquia foi fundada em 1967 como New Jersey Americans, mudando de nome para New York Nets e, em 2012, para Brooklyn Nets. O time teve grande sucesso na ABA com Julius Erving e conquistou dois títulos da liga. Atualmente, a equipe está em reconstrução com um elenco jovem e promissor.'
    },
    'bulls': {
        'name': 'Chicago Bulls',
        'logo': 'bulls.png',
        'players': [
            {'name': 'DeMar DeRozan', 'number': 11},
            {'name': 'Zach LaVine', 'number': 8},
            {'name': 'Nikola Vucevic', 'number': 9},
            {'name': 'Coby White', 'number': 0},
            {'name': 'Alex Caruso', 'number': 6}
        ],
        'history': 'O Chicago Bulls foi fundado em 1966. A equipe é mais conhecida por sua dinastia nos anos 90, liderada por Michael Jordan e Scottie Pippen, que popularizou a NBA mundialmente e conquistou seis títulos em oito anos.'
    }
}

@app.route('/')
def home():
    return render_template('index.html', teams=teams_data)

@app.route('/team/<team_id>')
def team_page(team_id):
    team = teams_data.get(team_id)
    if not team:
        return "Time não encontrado", 404
    return render_template('team.html', team=team)

if __name__ == '__main__':
    app.run(debug=True)