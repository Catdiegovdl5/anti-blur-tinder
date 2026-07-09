// O CSS garante a maior parte do trabalho, 
// mas o content.js procura elementos específicos e remove classes de blur dinamicamente.

function removeBlur() {
    // 1. Remove qualquer filter: blur() dos estilos inline
    const elementsWithStyle = document.querySelectorAll('[style*="blur"]');
    elementsWithStyle.forEach(el => {
        el.style.filter = 'none';
    });

    // 2. Busca por classes que contêm 'blur' (muitas vezes geradas dinamicamente)
    const allElements = document.querySelectorAll('*');
    allElements.forEach(el => {
        // Se a classe conter blur, removemos
        Array.from(el.classList).forEach(className => {
            if (className.toLowerCase().includes('blur')) {
                el.classList.remove(className);
            }
        });
    });

    // Ocasionalmente, o Tinder injeta imagens em background de baixíssima resolução
    // Esse script também poderia fazer chamadas para buscar a imagem hi-res, mas
    // inicialmente a remoção do blur visual é o primeiro passo.
}

// Cria um MutationObserver para lidar com elementos carregados assincronamente (React/Tinder SPA)
const observer = new MutationObserver((mutations) => {
    let shouldUpdate = false;
    for (let mutation of mutations) {
        if (mutation.addedNodes.length) {
            shouldUpdate = true;
            break;
        }
    }
    if (shouldUpdate) {
        removeBlur();
    }
});

// Inicia a observação no body do documento
observer.observe(document.body, {
    childList: true,
    subtree: true
});

// Roda a primeira vez
removeBlur();
