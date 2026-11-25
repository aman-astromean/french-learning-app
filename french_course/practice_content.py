"""Original interactive practice; external worksheets inform topics, not copied items."""
import json

SOURCE='https://www.liveworksheets.com/search-worksheets/language/fr'

def item(kind,prompt,answer,explanation,**extra):
    return dict(kind=kind,prompt=prompt,answer=answer,explanation=explanation,**extra)

def starter_packs():
    # Level labels are practice targets, not proficiency certification.
    specs=[
      ('A0','First sounds, numbers and objects','🔤',
       [('🍎','une pomme'),('🐈','un chat'),('📚','des livres'),('🏠','une maison')],
       [('Count: 🍎 🍎 🍎 → ___','trois','Trois means three.'),('Complete: un, deux, ___','trois','The next number is trois.'),('Complete: huit, neuf, ___','dix','Dix means ten.')],
       [('The letter name B is bé.',True,'The letter name is bé; a letter name is not always its sound inside a word.'),('The spelling ou in vous has the same vowel as u in tu.',False,'Vous has /u/; tu has /y/.'),('Quatre means four.',True,'Quatre = 4.')],
       [('zéro','0'),('cinq','5'),('dix','10'),('vingt','20')],
       [('Choose the word for ☀️',['le soleil','la pluie','la neige'],0,'Le soleil means the sun.')]),
      ('A1','Everyday sentences','☕',
       [('🥖','du pain'),('💧','de l’eau'),('☕','un café'),('🚲','un vélo')],
       [('Nous ___ français. (parler)','parlons','With nous, regular -er verbs take -ons.'),('Tu ___ à Toronto. (habiter)','habites','With tu, habiter becomes habites.'),('Elle a ___ voiture. (a car)','une','Voiture is feminine: une voiture.'),('Je ne mange ___ de viande.','pas','Ne…pas surrounds the finite verb.')],
       [('Dans « ma sœur », ma refers to a feminine singular noun.',True,'The possessive agrees with sœur, not with the owner.'),('« Nous parle français » is correct.',False,'Use nous parlons.'),('« Il est graphiste » can describe a profession.',True,'An unmodified profession normally has no article after être.')],
       [('je suis','I am'),('tu as','you have'),('nous parlons','we speak'),('ils habitent','they live')],
       [('Choose the sentence for 🚗 → 🏢',['Je vais au bureau en voiture.','Je vais au bureau à pied.','Je dors dans le jardin.'],0,'En voiture means by car.')]),
      ('A2','Routines and completed events','🧳',
       [('🧥','un manteau'),('🚉','une gare'),('🎫','un billet'),('🧳','une valise')],
       [('Hier, nous ___ visité le musée.','avons','Passé composé: nous avons + past participle.'),('Elle est ___ tôt. (arriver)','arrivée','With être, arrivée agrees with elle.'),('Je ___ lève à sept heures.','me','Se lever uses me with je.'),('Il faut ___ avant midi. (finish)','finir','Il faut can be followed by an infinitive.')],
       [('« Je viens de manger » describes a recent past event.',True,'Venir de + infinitive expresses the recent past.'),('« Elle s’est lavée les mains » is the standard agreement.',False,'Use elle s’est lavé les mains: the direct object follows.'),('« Je vais sortir » expresses a near-future plan.',True,'Aller in the present + infinitive expresses futur proche.')],
       [('hier','yesterday'),('demain','tomorrow'),('depuis lundi','since Monday'),('pendant une heure','for one hour')],
       [('Select a polite request.',['Pourriez-vous répéter ?','Tu répété demain.','Vous répéter hier.'],0,'Pourriez-vous + infinitive is a courteous request.')]),
      ('B1','Narrate and explain','🗣️',[],
       [('Quand tu as appelé, je ___. (dormir, imparfait)','dormais','The imperfect describes the ongoing background action.'),('Si tu viens, nous ___ ensemble. (manger, futur)','mangerons','An open condition uses si + present, then future.'),('Il faut que tu ___ à l’heure. (être)','sois','Il faut que takes the subjunctive.')],
       [('Ne…que expresses restriction.',True,'Je n’ai que deux livres means I have only two books.'),('Every que clause requires the subjunctive.',False,'Je pense qu’il vient uses the indicative.'),('« Je lui téléphone » can replace « Je téléphone à Marie ».',True,'Lui replaces an indirect object referring to a person.')],
       [('pourtant','nevertheless'),('puisque','since / because'),('en revanche','on the other hand'),('afin de','in order to')],
       [('Choose a concession.',['Il pleut, mais nous sortons.','Nous sortons parce qu’il fait beau.','Nous sortons pour acheter du pain.'],0,'Mais introduces the contrast here.')]),
      ('B2','Arguments and time relations','🧭',[],
       [('Si nous avions su, nous ___ venus.','serions','Past counterfactual: si + pluperfect, then past conditional.'),('La salle dans ___ nous travaillons est calme.','laquelle','Après dans, laquelle agrees with salle.'),('Bien qu’il ___ tard, nous continuons. (être)','soit','Bien que takes the subjunctive.')],
       [('A correlation proves causation.',False,'Several explanations can fit the same observation.'),('The passive can omit the agent.',True,'Le dossier a été envoyé does not name the sender.'),('Après que normally requires the subjunctive in standard French.',False,'Après que takes the indicative; avant que takes the subjunctive.')],
       [('faute de','for lack of'),('bien que','although'),('à moins que','unless'),('sous réserve de','subject to')],
       [('A poll has 20 replies out of 100 invitations. Which conclusion is justified?',['These replies describe the respondents.','All 100 people agree.','Everyone who did not reply disagrees.'],0,'Do not generalise beyond the observed responses.')]),
      ('C1','Cohesion, evidence and register','🧩',[],
       [('Les résultats sont limités ; ___, ils restent utiles. (nevertheless)','néanmoins','Néanmoins introduces a concession. Preserve the accent.'),('Cette décision dépend des moyens ___ nous disposons.','dont','Disposer de calls for dont.'),('Nous avons recensé les obstacles ___ il faut tenir compte.','dont','Tenir compte de calls for dont.')],
       [('A neutral synthesis may silently turn an uncertain claim into a fact.',False,'Preserve the original claim’s modality and attribution.'),('Nominalisation can obscure the actor.',True,'La validation sera effectuée does not identify who validates.'),('A small survey may be useful without representing everyone.',True,'Its scope must be stated accurately.')],
       [('en l’état','as matters stand'),('à cet égard','in this respect'),('en dépit de','despite'),('s’agissant de','regarding')],
       [('Which sentence preserves uncertainty?',['Les données suggèrent une amélioration possible.','Les données prouvent un succès universel.','Tous les usagers sont satisfaits.'],0,'Suggèrent and possible preserve a tentative interpretation.')]),
      ('C2','Nuance and communicative precision','🔎',[],
       [('Nous pourrions accepter, ___ réserve de confirmation.','sous','Sous réserve de marks an explicit condition.'),('Ces deux indices ne suffisent pas ___ eux seuls à conclure.','à','À eux seuls limits the evidential strength.'),('Il ne s’agit pas de refuser, ___ de préciser les conditions.','mais','Mais introduces the intended correction to the initial interpretation.')],
       [('« Nous pourrions vous accueillir » necessarily confirms a booking.',False,'The conditional can offer a possibility without a commitment.'),('An ironic interpretation always follows from a sentence alone.',False,'Context, shared knowledge and tone affect interpretation.'),('A faithful reformulation preserves both scope and commitment.',True,'Do not turn plusieurs accepteraient into tous acceptent.')],
       [('à plus forte raison','all the more so'),('pour autant','on that account'),('en filigrane','implicitly / beneath the surface'),('mettre de l’eau dans son vin','moderate one’s demands')],
       [('Which statement avoids attributing an unsupported motive?',['La proposition pourrait réduire l’accès de certains publics.','Les auteurs veulent forcément exclure ces publics.','Leurs intentions sont nécessairement hostiles.'],0,'Criticise an observable or plausible consequence without inventing intent.')]),
    ]
    packs=[]
    for level,title,cue,visual,blanks,truth,pairs,choices in specs:
        tasks=[]
        for picture,answer in visual:
            options=[answer]+[v for _,v in visual if v!=answer][:2]
            tasks.append(item('choice','Choose the French label.',answer,'Match the pictured object to its French name.',cue=picture,options=options))
        tasks += [item('blank',prompt,answer,why) for prompt,answer,why in blanks]
        tasks += [item('true_false',prompt,answer,why) for prompt,answer,why in truth]
        tasks.append(item('match','Match each French item to its meaning.',pairs,'Review the French phrase and its meaning together.'))
        tasks += [item('choice',prompt,options[correct],why,options=options) for prompt,options,correct,why in choices]
        packs.append(dict(id='foundation-'+level,level=level,title=title,cue=cue,topic='Foundations' if level in ('A0','A1') else 'Grammar & meaning',context='',tasks=tasks))
    return packs


def apply(db):
    db.executescript('''
      CREATE TABLE practice_sets(id TEXT PRIMARY KEY, level_code TEXT NOT NULL REFERENCES levels(code), title TEXT NOT NULL, topic TEXT NOT NULL, cue TEXT NOT NULL, context_fr TEXT NOT NULL, authorship TEXT NOT NULL DEFAULT 'project_authored');
      CREATE TABLE practice_items(id TEXT PRIMARY KEY,set_id TEXT NOT NULL REFERENCES practice_sets(id),position INTEGER NOT NULL,kind TEXT NOT NULL CHECK(kind IN ('choice','blank','true_false','match','order')),payload_json TEXT NOT NULL CHECK(json_valid(payload_json)),UNIQUE(set_id,position));
      CREATE INDEX idx_practice_level ON practice_sets(level_code);
    ''')
    packs=starter_packs()
    for pid,level,title,pattern,explanation,fr,en,error in db.execute('SELECT id,level_code,title,pattern,explanation,example_fr,example_en,common_error FROM sentence_patterns ORDER BY id'):
        tasks=[item('order','Build the model sentence: '+en,fr,explanation+' '+error,tokens=fr.split())]
        tasks.append(item('blank','Recall the model sentence: '+en,fr,explanation,hint=pattern))
        packs.append(dict(id=f'pattern-{pid}',level=level,title=title,cue='🧱',topic='Sentence building',context='',tasks=tasks))
    for uid,level,title in db.execute('SELECT p.unit_id,u.level_code,p.title FROM skill_packs p JOIN units u ON u.id=p.unit_id ORDER BY p.unit_id'):
        resources=db.execute('SELECT id,text_fr FROM skill_resources WHERE unit_id=? ORDER BY id',(uid,)).fetchall()
        tasks=[]
        for rid,text in resources:
            for qid,prompt,evidence,explanation in db.execute('SELECT id,prompt_fr,evidence_fr,explanation_en FROM comprehension_questions WHERE resource_id=? ORDER BY position',(rid,)):
                opts=db.execute('SELECT text_fr,correct FROM comprehension_options WHERE question_id=? ORDER BY position',(qid,)).fetchall()
                tasks.append(item('choice',prompt,next(t for t,c in opts if c),explanation,options=[t for t,c in opts],context=text))
        packs.append(dict(id=f'reading-{uid}',level=level,title=title,cue='📖',topic='Reading & dialogue',context='',tasks=tasks))
    for pack in packs:
        db.execute('INSERT INTO practice_sets(id,level_code,title,topic,cue,context_fr) VALUES (?,?,?,?,?,?)',(pack['id'],pack['level'],pack['title'],pack['topic'],pack['cue'],pack['context']))
        for i,task in enumerate(pack['tasks'],1):
            task['id']=pack['id']+'-'+str(i)
            db.execute('INSERT INTO practice_items VALUES (?,?,?,?,?)',(task['id'],pack['id'],i,task['kind'],json.dumps(task,ensure_ascii=False)))
