let currentIndex = 0;
const studiedCards = new Set();
const wordElement = document.getElementById("word");
const meaningElement = document.getElementById("meaning");
const exampleElement = document.getElementById("example");
const counterElement = document.getElementById("cardCounter");

const flashcard = document.getElementById("flashcard");

const prevBtn = document.getElementById("prevBtn");
const nextBtn = document.getElementById("nextBtn");

const favoriteBtn = document.getElementById("favoriteBtn");
const speakBtn = document.getElementById("speakBtn");


function loadCard(index){

    if(vocabulary.length === 0) return;

    const card = vocabulary[index];

    wordElement.textContent = card.word;

    meaningElement.textContent = card.meaning;

    exampleElement.textContent =
        card.example || "No example available.";

    counterElement.textContent =
        `Card ${index + 1} of ${vocabulary.length}`;

    flashcard.classList.remove("flip");

    if(card.favorite){

        favoriteBtn.innerHTML = "❤️ Favorited";

    }
    else{

        favoriteBtn.innerHTML = "🤍 Favorite";

    }

    prevBtn.disabled = index === 0;

    nextBtn.disabled = index === vocabulary.length - 1;

}


// ---------- Flip Card ----------

flashcard.addEventListener("click", async function(){

    flashcard.classList.toggle("flip");

    const card = vocabulary[currentIndex];

    if(studiedCards.has(card.id)){
        return;
    }

    studiedCards.add(card.id);

    try{

        await fetch(`/study-progress/${card.id}/`);

    }
    catch(error){

        console.log(error);

    }

});

// ---------- Next ----------

nextBtn.addEventListener("click",function(){

    if(currentIndex < vocabulary.length-1){

        currentIndex++;

        loadCard(currentIndex);

    }

});


// ---------- Previous ----------

prevBtn.addEventListener("click",function(){

    if(currentIndex>0){

        currentIndex--;

        loadCard(currentIndex);

    }

});


// ---------- Pronounce ----------

speakBtn.addEventListener("click",function(){

    const speech = new SpeechSynthesisUtterance(
        vocabulary[currentIndex].word
    );

    speech.lang = "en-US";

    speech.rate = 0.9;

    window.speechSynthesis.cancel();

    window.speechSynthesis.speak(speech);

});


// ---------- Favorite ----------

// ---------- Study Favorite ----------

favoriteBtn.addEventListener("click", async function(){

    const card = vocabulary[currentIndex];

    try{

        const response = await fetch(`/study-favorite/${card.id}/`);

        const data = await response.json();

        if(data.success){

            card.favorite = data.favorite;

            favoriteBtn.innerHTML = card.favorite
                ? "❤️ Favorited"
                : "🤍 Favorite";

        }

    }
    catch(error){

        console.log(error);

    }

});


// ---------- Load First Card ----------

loadCard(currentIndex);