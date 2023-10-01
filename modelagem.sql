
-- Tabela de Setores
CREATE TABLE Setores (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    descricao TEXT,
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_alteracao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    criado_por INT,
    modificado_por INT,
    FOREIGN KEY (criado_por) REFERENCES auth_user(id),
    FOREIGN KEY (modificado_por) REFERENCES auth_user(id)
);

CREATE TABLE SetorUsers(
 id INT PRIMARY KEY AUTO_INCREMENT,
 FOREIGN KEY (user_id) REFERENCES auth_user(id), 
 FOREIGN KEY (setor_id) REFERENCES Setores(id),
 responsalvel boolean 
);


-- Tabela de Fornecedores
CREATE TABLE Fornecedores (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    endereco VARCHAR(255),
    telefone VARCHAR(20),
    email VARCHAR(255),
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_alteracao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    criado_por INT,
    modificado_por INT,
    FOREIGN KEY (criado_por) REFERENCES auth_user(id),
    FOREIGN KEY (modificado_por) REFERENCES auth_user(id)
);

-- Tabela de Produtos (Insumos)
CREATE TABLE Produtos (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    tipo VARCHAR(50), --insumo
    valor_compra DECIMAL(10, 2),
    prazo_validade DATE,
    quantidade_disponivel INT, -- Controle de quantidade
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_alteracao TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    criado_por INT,
    modificado_por INT,
    FOREIGN KEY (criado_por) REFERENCES auth_user(id),
    FOREIGN KEY (modificado_por) REFERENCES auth_user(id)
);

-- Tabela de Transacoes (Compra, Doacao, Entrada e Saída)
CREATE TABLE Transacoes (
    id INT PRIMARY KEY AUTO_INCREMENT,
    produto_id INT,
    fornecedor_id INT,
    quantidade INT,
    valor DECIMAL(10, 2),
    tipo_transacao ENUM('Entrada Compra', 'Entrada Doação', 'Saída') NOT NULL, -- Atualizado com valores adicionais
    data_transacao DATE,
    'status' ENUM('Aguardando do Confirmação Responsavel', 'Finalizado') NOT NULL, -- Atualizado com valores adicionais
    FOREIGN KEY (confirmacao_usuario) REFERENCES auth_user(id),
    FOREIGN KEY (criado_por) REFERENCES auth_user(id),
    FOREIGN KEY (modificado_por) REFERENCES auth_user(id)
    FOREIGN KEY (produto_id) REFERENCES Produtos(id),
    FOREIGN KEY (fornecedor_id) REFERENCES Fornecedores(id)
);



