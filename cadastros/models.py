from django.db import models


class Empreendedor(models.Model):
    TIPO_CHOICES = [
        ('PF', 'Pessoa Física'),
        ('PJ', 'Pessoa Jurídica'),
    ]
    
    tipo = models.CharField(max_length=2, choices=TIPO_CHOICES, default='PF')
    nome_razao_social = models.CharField(max_length=255)
    cpf_cnpj = models.CharField(max_length=18, unique=True)
    email = models.EmailField()
    telefone = models.CharField(max_length=15)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    # Cadastro Socioeconômico (Exemplos)
    renda_mensal = models.DecimalField(max_digits=10, decimal_places=2)
    endereco = models.TextField()

    def __str__(self):
        return f"{self.nome_razao_social} ({self.cpf_cnpj})"


class Documento(models.Model):
    empreendedor = models.ForeignKey(Empreendedor, on_delete=models.CASCADE, related_name='documentos')
    descricao = models.CharField(max_length=100)  # Ex: "RG", "Comprovante de Residência"
    arquivo = models.FileField(upload_to='documentos_empreendedores/')
    data_upload = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.descricao} - {self.empreendedor.nome_razao_social}"


class HistoricoCredito(models.Model):
    empreendedor = models.ForeignKey(Empreendedor, on_delete=models.CASCADE, related_name='historico_credito')
    data_analise = models.DateField()
    pontuacao_score = models.IntegerField()
    observacoes = models.TextField()

    def __str__(self):
        return f"Análise {self.empreendedor.nome_razao_social} - {self.data_analise}"
