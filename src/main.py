"""
04.
main.py
creates the embeddings and saves them in AI Search

"""

from embedding import createEmbedding
from chunking import (getPagesFromPdf, getChunks)
from saveToIndex import saveToSearchIndex

pdf_file = "data/32016R0679_EN.pdf"
index = "team00"


if __name__=="__main__":
    text = getPagesFromPdf(pdf_file)
    chunks = getChunks(text)

    for iii, chunk in enumerate(chunks):
        embedding = createEmbedding(chunk)
        saveToSearchIndex(
            index, 
            str(iii),
            chunk,
            embedding
        )

