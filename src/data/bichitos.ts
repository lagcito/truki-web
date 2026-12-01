// Bichitos coleccionables: las insignias de la cuenta. La API dice cuáles ganó cada uno
// (truki-api, /api/yo → bichitos) a partir de las fechas de sus compras.
// Dibujos: marca-assets/bichitos/generar_bichitos.py → public/img/bichitos/<id>.svg
export interface Bichito { id: string; nombre: string; como: string; nota: string; fondo: string }

export const BICHITOS: Bichito[] = [
  { id: "fundador", nombre: "Bichito fundador", como: "Comprá antes del 31 de diciembre", nota: "De los primeros en la mesa. No vuelve a salir.", fondo: "#E4F1FA" },
  { id: "navideno", nombre: "Bichito navideño", como: "Comprá entre el 1 y el 25 de diciembre", nota: "Edición de temporada.", fondo: "#FBE3DF" },
  { id: "veraniego", nombre: "Bichito veraniego", como: "Comprá en enero o febrero", nota: "Edición de temporada.", fondo: "#FFF1C9" },
];
