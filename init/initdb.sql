-- Caso precise de configurações adicionais, como charset ou collation:
CREATE DATABASE IF NOT EXISTS `epioneInventory`
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
-- Exemplo de grant (já que criamos usuário via ENV):
GRANT ALL PRIVILEGES ON `epioneInventory`.* TO 'admin'@'%';
FLUSH PRIVILEGES;