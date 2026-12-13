function doGet() {
  return HtmlService.createHtmlOutputFromFile('Index')
    .setTitle('Laboratório Visual de Cálculo')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1');
}
