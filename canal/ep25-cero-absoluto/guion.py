from formato import F
TITULO="El cero absoluto: ¿por qué no se puede enfriar más?"
TONO=0
ESCENAS=[
("gancho","Hay un fondo","Termómetro que baja sin parar y choca con el fondo.",F("""
Para el calor, no hay un techo conocido a la vista. Mil grados. Un millón. Mil millones. Se puede seguir.
Pero para el frío, hay un fondo. Un número exacto. Doscientos setenta y tres coma quince grados bajo cero.
Más frío que eso, no hay nada. En ninguna parte. Ni en el rincón más oscuro del universo.
Y aquí viene lo más raro. Nadie llegó nunca. Y nadie va a llegar.
Pero en el intento, la materia empieza a hacer cosas que parecen magia.
""")),
("intro","Presentación","Logo animado del canal.",[]),
("frio","El frío no existe","Partículas bailando rápido y lento; taza caliente; pista de baile.",F("""
Empecemos por una sorpresa. El frío no existe. Al menos, no como una cosa.
Todo lo que tocas está hecho de partículas, y todas se mueven. Todo el tiempo. Imagina una pista de baile. Si la música es fuerte, todos saltan y se chocan. Eso es algo caliente.
Si la música baja, se mueven más lento. Eso es algo frío.
Eso es la temperatura. Cuánto baila la materia.
Entonces, el frío no entra por la ventana. Lo que pasa es que el calor se va. Cuando tocas un metal y lo sientes helado, no te está dando frío. Te está robando calor.
Así que cuando te gritaban «cierra, que entra el frío», era exactamente al revés. Se escapaba el calor.
""")),
("fondo_","Por eso hay un fondo","Música que baja hasta cero; partículas quietas; -273,15.",F("""
Y ahora se entiende por qué hay un fondo.
La música puede subir todo lo que quieras. Pero si la bajas, y la bajas, y la bajas, en algún momento llega el silencio. No hay nada más bajo que el silencio. Puedes apagar la radio, cerrar la puerta y taparte los oídos. Pero no puedes escuchar menos que nada.
Cuando las partículas ya no pueden bailar más lento, no queda más calor para sacar. Llegaste al último escalón de la escalera. Ese es el cero absoluto.
No es que no tengamos una nevera lo bastante buena. Es que no puedes quitarle nada a un bolsillo vacío.
""")),
("globo_","Cómo lo encontraron sin llegar","Globo que se achica en frío; gráfica que apunta a -273; Kelvin.",F("""
¿Y cómo supieron el número, si nadie llegó?
Haz esto en tu casa. Infla un globo, y mételo en el congelador. Al rato, está más chico. No perdió aire. El aire se enfrió, empuja menos, y ocupa menos lugar. Sácalo, déjalo en la mesa, y vuelve a crecer solo.
Los científicos midieron eso con muchísimo cuidado. Cada grado menos, el gas se encoge un poquito. Siempre lo mismo.
Entonces hicieron un dibujo, con una línea recta, y la siguieron con la regla. ¿Dónde llegaría el gas a ocupar cero? Con todos los gases, la línea apuntaba al mismo lugar. Menos doscientos setenta y tres.
Encontraron el fondo del pozo sin bajar. Solo mirando hacia dónde iba la cuerda.
""")),
("kelvin_","El doble de calor","Termómetro Celsius y Kelvin; 10 y 20 grados; 283 y 293.",F("""
Por eso los científicos usan otra regla. Se llama kelvin, y empieza a contar desde el fondo de verdad.
El cero de tu termómetro es un invento. Alguien eligió el punto en el que se congela el agua, porque era cómodo. Nada más.
Y eso nos engaña. Si ayer hizo diez grados, y hoy hace veinte, ¿hace el doble de calor? Parece que sí. Pero no.
Contado desde el fondo, ayer hacía doscientos ochenta y tres. Y hoy, doscientos noventa y tres. Apenas un poquito más.
Para que de verdad hiciera el doble, hoy tendría que hacer casi trescientos grados. Llévate protector solar.
""")),
("cta","Pausa","Botones animados: me gusta, compartir y suscribirse.",F("""
Si ya sentiste un escalofrío, aprovecha: dale me gusta, comparte y suscríbete. Que ahora empezamos a bajar.
""")),
("escalera_","Bajando la escalera del frío","Ascensor del frío: Antártida, Luna, nitrógeno, espacio, nebulosa.",F("""
Vamos a bajar en ascensor.
Primer piso. Tu congelador. Dieciocho bajo cero.
Segundo. La Antártida, el día más frío que se midió en una estación. Ochenta y nueve bajo cero. Ahí, si lanzas una taza de agua hirviendo al aire, cae convertida en nieve.
Seguimos. Un cráter de la Luna donde nunca dio el Sol. Doscientos cuarenta y ocho bajo cero. Más frío que Plutón.
Y casi al fondo, el espacio vacío. Doscientos setenta bajo cero. No es cero, porque todavía queda la tibieza del Big Bang.
¿Y el lugar más frío del universo que conocemos? No está en el espacio. Está en la Tierra. En un laboratorio.
""")),
("rosa","Flores de vidrio","Nitrógeno líquido, rosa que se rompe, helado instantáneo, plátano martillo.",F("""
Antes de seguir, paremos un segundo en el piso ciento noventa y seis bajo cero.
A esa temperatura, el aire que respiras se vuelve líquido. El nitrógeno se puede servir con un cucharón, y hierve sobre una mesa como si estuviera al fuego.
Si metes una rosa y la golpeas, se rompe como un vaso. Con un plátano congelado, puedes clavar un clavo.
Y si lo echas sobre crema con azúcar, en un minuto tienes helado. El más suave que probaste, porque los cristales de hielo no tienen tiempo de crecer.
Eso sí: en casa, no. Quema igual que el fuego.
""")),
("super","Electricidad sin roce","Kamerlingh Onnes 1911; cable con electrones sin chocar; imán que levita; resonancia.",F("""
Bajemos más. A doscientos sesenta y nueve bajo cero, se vuelve líquido hasta el helio. Lo logró un holandés, en mil novecientos ocho.
Tres años después metió ahí un hilo de mercurio, y le pasó electricidad. Y la resistencia desapareció. No bajó. Desapareció.
Imagina un pasillo lleno de gente. Caminar por ahí cuesta, te chocas con todos. Eso es la electricidad en un cable. Por eso el cargador se calienta. Y de repente, como en un baile ensayado, todos se apartan a la vez. Pasas sin tocar a nadie.
Una corriente en un anillo así, puede girar durante años sin una pila. Nadie la empuja. Simplemente, no hay nada que la detenga.
Si alguna vez te hicieron una resonancia, estuviste adentro de uno de esos imanes. A pocos grados del fondo.
""")),
("fluido","El líquido que trepa","Helio superfluido trepando el vaso, girando sin parar, pasando por poros.",F("""
Y si enfrías ese helio dos grados más, se vuelve loco.
De golpe deja de burbujear, y pierde todo el roce. Si lo revuelves como un café, puede seguir girando casi para siempre.
Se escapa por agujeritos por los que no pasa ningún líquido.
Y lo mejor. Si lo dejas en un vaso, trepa. Sube por la pared, en una capa finísima, pasa por encima del borde, y gotea por abajo. El vaso se vacía solo. Como si el líquido decidiera irse a su casa.
No es un truco. Está filmado. Se llama superfluido.
""")),
("laser","Enfriar con luz","Láseres frenando un átomo; pelotas de ping pong contra bola de boliche; cuchara soplando café.",F("""
¿Y cómo se enfría algo todavía más? Con láser. Sí, con luz.
Imagina una bola de boliche que viene rodando. Le tiras pelotitas de ping pong, de frente. Una no hace nada. Miles, la frenan.
Con los átomos es igual. Cada poquito de luz les da un golpecito, justo en contra. Y frenar un átomo, ya lo sabes, es enfriarlo. Miles y miles de golpecitos después, un átomo que iba más rápido que un avión, va casi a paso de hombre.
Después se hace lo mismo que tú con el café. Soplas, y se va lo más caliente. Dejan escapar los átomos más rápidos, y lo que queda está más frío.
Así llegamos a menos de una milmillonésima de grado del fondo.
""")),
("condensado","Miles que son uno","Átomos como ondas que se ensanchan y se funden; multitud cantando; 1995.",F("""
Y ahí, a un pelo del cero, pasa lo más extraño de todo.
Los átomos dejan de ser bolitas, cada uno por su lado. Se estiran, se ponen borrosos, se superponen. Y de pronto, miles de átomos se comportan como si fueran uno solo.
Es como un estadio lleno, con cada uno hablando de lo suyo. Y de repente, todos cantan la misma nota. Ya no oyes personas. Oyes una sola voz.
Einstein lo anunció en mil novecientos veinticinco, con una idea de un joven indio, Bose. Tardamos setenta años en poder verlo.
Es un quinto estado de la materia. No es sólido, ni líquido, ni gas, ni plasma. Y hasta donde sabemos, solo apareció cuando nosotros lo fabricamos.
""")),
("sirve","¿Y para qué sirve?","Tren que levita; reloj atómico y GPS; computadora cuántica dorada; estación espacial.",F("""
¿Y todo esto sirve para algo? Muchísimo. Y ya lo estás usando.
Los relojes que guían el GPS de tu teléfono, y los que marcan la hora del mundo, funcionan con átomos. Y los mejores, los enfrían con láser. Un átomo quieto se deja medir mejor. Como una foto: si se mueve, sale borrosa.
En Japón hay un tren de prueba que flota sobre imanes helados. Pasó los seiscientos kilómetros por hora. Sin tocar las vías.
Y muchas computadoras cuánticas viven dentro de una nevera dorada, más fría que el espacio exterior. Porque el más mínimo calor les borra la cuenta.
Hasta en la Estación Espacial hay un laboratorio de átomos fríos. Allí arriba no se caen, y se los puede mirar más tiempo.
""")),
("rana","La vida contra el frío","Rana congelada que revive; tardígrado; persona con guantes.",F("""
¿Y la vida? ¿Hasta dónde aguanta?
Nosotros, poco. Si tu cuerpo baja apenas diez grados, el corazón está en peligro.
Pero en los bosques de Canadá hay una rana que pasa el invierno congelada. De verdad. Se le para el corazón, no respira, y la mitad del agua de su cuerpo es hielo. Fabrica una especie de jarabe que protege sus células. Llega la primavera, se descongela, y se va saltando.
Y el campeón es el oso de agua. Un bichito más chico que un grano de sal. Lo enfriaron hasta una fracción de grado del cero absoluto. Lo calentaron despacito. Y alguno siguió caminando.
""")),
("nunca","Por qué nadie llega","Escalones que se achican a la mitad; temblor cuántico; 0 K inalcanzable.",F("""
¿Y por qué no damos el último pasito?
Porque para enfriar algo, necesitas otra cosa más fría a donde mandar el calor. Y más frío que cero, no hay nada.
Cada paso cuesta más que el anterior. Es como caminar hacia una pared, avanzando siempre la mitad de lo que falta. Te acercas, y te acercas. Y nunca la tocas.
Y aunque llegaras, no encontrarías quietud total. La física cuántica no lo permite. Siempre queda un temblorcito mínimo.
Resulta que el universo no sabe quedarse quieto.
""")),
("cierre","Lo que nos llevamos","Resumen en tres ideas y tarjeta final.",F("""
Hagamos un repaso.
Uno. El frío no existe. Es calor que se fue.
Dos. El fondo está en menos doscientos setenta y tres coma quince. Ahí ya no queda nada para sacar.
Y tres. Cerca de ese fondo, la electricidad no roza, los líquidos trepan, y miles de átomos se vuelven uno.
Esta noche, cuando abras el congelador, piensa que para el universo, eso es un día de calor.
Si te gustó, dale me gusta, compártelo y suscríbete. Y cuéntanos: ¿cuál es el lugar más frío donde estuviste?
En el próximo episodio vamos a hablar de la sustancia más cara del mundo. Está en los plátanos, y si te toca, desapareces: la antimateria. Hasta entonces. Y recuerda: ahora lo sabes.
""")),
]
DECIR={"boliche":"boliche"}
SFX=[("gancho",1,.5,"brillo"),("fondo_",2,.7,"brillo"),("super",1,.7,"brillo"),("condensado",1,.7,"brillo"),("cierre",0,0,"brillo")]
IDEAS=[("El frío es calor que se fue","temperatura = cuánto baila la materia"),("El fondo: -273,15 °C","ya no queda nada para sacar"),("Cerca del fondo, magia","corriente sin roce, líquidos que trepan")]
PROX=["La antimateria:","si te toca, desapareces"]
MINI=["¿POR QUÉ NO","HAY MÁS","FRÍO?"]
SHORTS=[("frio",0,5,"El frío no existe"),("fluido",0,4,"El líquido que se escapa solo del vaso"),("condensado",0,4,"El quinto estado de la materia")]
DESCRIPCION="Para el frío hay un fondo: -273,15 grados. Nadie llegó nunca y nadie va a llegar, pero cerca de él la materia hace cosas que parecen magia. Por qué el frío no existe, cómo se enfría con láser, qué es un superfluido y qué pasa cuando miles de átomos se vuelven uno solo."
ETIQUETAS="cero absoluto, temperatura, superconductividad, superfluido, condensado de Bose-Einstein, Kelvin, nitrógeno líquido, física explicada, divulgación científica"
